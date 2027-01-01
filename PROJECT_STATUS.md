# PRSpec project status

## Milestone A

The `PRSpec/PRSpec` project fork published [PRSpec 2.0.0](https://github.com/PRSpec/PRSpec/releases/tag/v2.0.0) from [`0344cd5`](https://github.com/PRSpec/PRSpec/commit/0344cd5f198822068cb18820a6b2f1bf957b486d).
[All five fork CI jobs](https://github.com/PRSpec/PRSpec/actions/runs/51776405070) passed. [Independent verification](https://github.com/PRSpec/PRSpec/actions/runs/51777977890) covered a clean installation and an anonymous container pull.
See the [integration guide](docs/integration.md), [immutable references](docs/release-2.0.0.md) and [verification record](VERIFICATION.md#public-ci). [TheDAO marked Milestone A complete](https://initiatives.thedao.fund/initiative/automated-eip-compliance-checks-for-ethereum-clients#milestones) on January 1, 2027, with all three criteria checked.

The [Besu fork run](docs/evidence/2026-11-12/besu-fork-e2e/README.md) and the [historical replay of PR #5786](pilot/besu/DEMO.md) are separate experiments. Neither establishes client-team adoption. See the [milestone tracker](docs/milestones.md) for outstanding work.

## Historical audit, November 10, 2026

The following snapshot describes `evidence-pilot` at the time of the tests. Use the [release checklist](docs/release-2.0.0.md) for current publication steps.

## ملخص بالعربي

_آخر تحديث 2026-11-10 07:45 UTC._

- **اتعمل واتتحقق منه:** طبقة witness حتمية لـ EIP-1559 وEIP-4844 على Besu وGeth وNethermind: 34 مطابق و0 مختلف، و2 من غير anchor. نفس الفحص شغال كمان على الفروع الحالية للعملاء. Fork Watch على تاريخ EIP-4844 الحقيقي، وعمود witness بيمسك 4 من 10 من غير API key. الفرع `evidence-pilot` اترفع على GitHub. 210 اختبارات ناجحة.
- **أول نتيجة LLM كاملة (Meta Muse، مش Gemini):** الـ 10 mutations على `muse-spark-1.3`: 6 confirmed و1 flagged و3 inconclusive و0 missed و0 errors. على كود Besu النظيف طلع 33 ملاحظة، والتحقق رفضها كلها، فمفيش أي false positive مؤكد. دي تجربة واحدة، مش نسبة اكتشاف.
- **Gemini:** المفتاح اشتغل وقت التجربة. `gemini-3.8-flash` كان بيرجع 503 طول اليوم. تجربة M3 على `gemini-3.6-flash` طلعت confirmed. التشغيل الكامل متوقف لأن المفتاح free tier وحده 20 طلب في اليوم لكل موديل.
- **حدود التحقق وقتها:** لم تبدأ مهام GitHub Actions في تشغيل 10 نوفمبر، ولم تكتمل تجربة Gemini الكاملة بسبب حد الطلبات. نتائج التشغيل اللاحق على فرع الإصدار موثقة في [سجل التحقق](VERIFICATION.md).

## Initial audit

### A. Decisive feature: Fork Watch + Witness

- **Planned** (plan page, Nov 2026): rulebook of atomic MUST/SHOULD/MAY rules from a pinned EIP; map to
  client code; LLM-written EEST-format witness verified on EELS; run on clients; drift radar per merged
  spec PR; a PoC in 48 h (Geth predeploy witness, or Nethermind #14030 replay, or EIP-7928 rulebook).
- **Before the November audit:** proposal only. No code, no tests. The Geth predeploy PoC is moot (fixed upstream
  in `26d0b2171`, covered by EEST).
- **Implemented in the audit:** a *deterministic* slice: `src/witness.py`, rulebooks
  `src/rules/eip-1559.yaml` (3 rules) and `eip-4844.yaml` (9 rules, with historical-name aliases), anchors
  for Besu/Geth/Nethermind, `prspec witness`, `prspec fork-watch`, 11 tests, evidence in
  `docs/evidence/2026-11-10/`. Recorded results included cross-client matrix (34/34), historical drift replay
  (exactly the 3 constants changed by EIPs `2511e0bc` fail), impact card.
- **Not implemented:** LLM-generated EEST witnesses, EELS verification, `t8n`/`consume` runs, the PR
  watcher service, MUST/SHOULD/MAY extraction from prose, the Nethermind #14030 replay (EIP-8272 is
  algorithmic, not a constant, so it needs the LLM layer or executable witnesses).
- **To make the full feature demonstrable:** [Engineering backlog](ROADMAP.md#engineering-backlog), items 1 and 2.

### B. Besu demo: Pilot Kit

- **Planned:** one-page explainer; read-only, non-blocking workflow with paths filter, minimal
  permissions, SHA-pinned actions; secret-free PR job + `workflow_run` LLM job; job summary + artifacts +
  at most one folded comment; distinct exit codes; `prspec.besu.yaml`; replay of 3–5 historical PRs;
  10-mutation scoreboard; 2-minute video; limitations section.
- **Already on `evidence-pilot`:** `pilot/besu/README.md`, `prspec.besu.yaml`,
  workflow pair, exit codes, pre-registered `mutations.yaml`, `scripts/mutation_scoreboard.py`,
  `besu-mutation-scoreboard.yml`.
- **Added on November 10:** witness column (4/10 caught deterministically, verified), Gemini 3.8 Flash pin,
  `config/` added to the Besu sparse checkout (needed by witnesses), `gemini-live.yml` that runs the
  scoreboard from `evidence-pilot` without merging to `main`.
- **Outstanding on November 10:** the full Gemini scoreboard, further historical replays, a Besu fork run, SARIF and the final video. The [November 12 results](docs/evidence/2026-11-12/besu-fork-e2e/README.md) document the later fork run.
- **Reproducible by another developer?** The deterministic part: yes, with `scripts/fetch_clients.sh`
  and the commands in `VERIFICATION.md`. The Gemini part: yes once they have a key; nothing depends on
  this machine.

### C. Release planning on November 10 (v1.8.0 → 2.0.0)

| Planned item | Status |
| --- | --- |
| Entry-point fix | Done (earlier), re-verified in a clean venv |
| Fail-closed exit codes | Done (earlier), extended to witness/fork-watch |
| Verification bound to claim identity | **Outstanding at the time.** Score is still a vote ratio; README says so |
| Pinned SHAs and cache keys | Client commit: done. EIP text for `analyze`: still fetched from a live branch. Witnesses: pinned |
| GitHub Action wrapper + SARIF + step summary | Step summaries done; reusable Action + SARIF not done |
| `OPENAI_BASE_URL` / local provider + `--no-cloud` | Done (2.0.0) |
| Model presets separated from provider/params | Done for Gemini/OpenAI/local (config + env overrides) |
| `pilot besu` command + replay mode | Not done (the kit uses the scoreboard script instead) |
| Soften "no other tool" README claim | Done; README rewritten for 2.0 |
| Version number | 2.0.0 (per maintainer), not 1.8.0 |

### Limits recorded on November 10

The original repository's CI run `42772789938` and Gemini run `42772789877` stopped before the first step. Docker was unavailable locally at the time.
The free Gemini quota was 20 requests per model per day and `gemini-3.8-flash` returned HTTP 503 on every probe. The one-mutation smoke test used about 92,000 tokens.
See the [dated verification record](VERIFICATION.md) for the exact outcomes and the later public CI baseline.
