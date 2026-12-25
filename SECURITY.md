# Security Policy

## Supported Versions

| Version | Supported          |
|---------|--------------------|
| 1.4.x   | Yes                |
| < 1.4   | No                 |

## Reporting a Vulnerability

PRSpec is a security research tool for the Ethereum ecosystem. We take security seriously.

If you discover a security vulnerability, please report it responsibly:

1. **Do NOT open a public issue.**
2. Email the maintainer directly (see contact info below).
3. Include a description of the vulnerability, steps to reproduce, and potential impact.
4. Allow up to 72 hours for an initial response.

## Security Considerations

### API Keys
- API keys are loaded from environment variables only, never hardcoded.
- The `.env` file is in `.gitignore` and is never committed.

### Data Handling
- PRSpec fetches publicly available source code from GitHub.
- Model analysis sends selected source and spec text to the configured provider. Verification resends context per finding.
- Protect reports (including raw responses), logs, `.spec_cache/`, `.code_cache/` and `.prspec-demo/` as sensitive. Never upload them automatically from private runs.
- No telemetry or analytics are collected.

### LLM Provider Trust
- By default, PRSpec uses Google Gemini. Code snippets are sent to Google's API.
- For private code use `prspec --no-cloud analyze -p local` with a trusted loopback server, explicit `--source-dir` and `--spec-file`, and a trusted config and working directory. See [integration](docs/integration.md).
- This guard restricts model endpoints. It cannot police forwarding or logging by a server, or disable public source downloads. Use network isolation for stronger guarantees.
- Review your LLM provider's data handling policies before analyzing private code.

## Contact

Maintainer: Safi El-Hassanine
GitHub: [@Fosurero](https://github.com/Fosurero)
