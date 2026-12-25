# Pin both the Python filesystem and the signed Debian archives used for Git.
# Rebuild the wheel from the checkout, without an unpinned PEP 517 environment.
FROM python:3.13.18-slim-bookworm@sha256:e7eb637a371cde6969075753238611dfda78dc9eeea4b5790708ebf4f1addee7 AS base
ARG SOURCE_DATE_EPOCH=1794268800
ENV PIP_DISABLE_PIP_VERSION_CHECK=1 PIP_NO_CACHE_DIR=1

FROM base AS builder
WORKDIR /build
COPY requirements-build.lock requirements.lock ./
RUN --mount=type=secret,id=ca,mode=0444 \
    if [ -s /run/secrets/ca ]; then export PIP_CERT=/run/secrets/ca; fi \
 && python -m pip install --require-hashes --only-binary=:all: -r requirements-build.lock \
 && python -m pip download --require-hashes --only-binary=:all: -r requirements.lock -d /deps
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN python -m pip wheel --no-index --no-build-isolation --no-deps -w /dist .

FROM scratch AS wheel
COPY --from=builder /dist/ /

FROM base
LABEL org.opencontainers.image.title="PRSpec" \
      org.opencontainers.image.version="2.0.0" \
      org.opencontainers.image.source="https://github.com/Fosurero/PRSpec" \
      org.opencontainers.image.licenses="MIT"
# Snapshot metadata expires by design. Keep package hashes, signatures and TLS checks enabled.
RUN --mount=type=secret,id=ca,mode=0444 \
    printf '%s\n' \
      'deb [check-valid-until=no] https://snapshot.debian.org/archive/debian/20261219T000000Z/ bookworm main' \
      'deb [check-valid-until=no] https://snapshot.debian.org/archive/debian-security/20261219T000000Z/ bookworm-security main' \
      > /etc/apt/sources.list \
 && rm -f /etc/apt/sources.list.d/debian.sources \
 && if [ -s /run/secrets/ca ]; then echo 'Acquire::https::CaInfo "/run/secrets/ca";' >/etc/apt/apt.conf.d/99buildca; fi \
 && apt-get -o APT::Update::Error-Mode=any update \
 && apt-get install -y --no-install-recommends git \
 && rm -rf /var/lib/apt/lists/* /etc/apt/apt.conf.d/99buildca
RUN --network=none --mount=from=builder,source=/,target=/build-stage,ro \
    python -m pip install --no-index --find-links=/build-stage/deps --no-compile \
      --require-hashes -r /build-stage/build/requirements.lock \
 && python -m pip install --no-index --no-deps --no-compile /build-stage/dist/prspec-2.0.0-*.whl \
 && python -m pip check && git --version \
 && useradd --create-home --uid 10001 prspec \
 && mkdir /work && chown prspec /work
USER prspec
WORKDIR /work
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
ENTRYPOINT ["prspec"]
CMD ["--help"]
