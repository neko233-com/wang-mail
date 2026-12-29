---
name: wang-mail
description: "Construct MIME email and exercise plaintext SMTP against caller-owned fixtures."
---

<!-- wang-library-agent-skill:v1 -->
# wang-mail

Use the exact package API, not a guessed standard-library equivalent.

- Package: `wang-mail`, manifest version `0.1.0`, entry `src/lib.wang`.
- Source revision: `eb16091856eb5dfd79ff407ed36a404f0bb7dcbc` (reviewed source, not a release tag).
- Catalog source evidence: `v0.1.0` (historical proof may differ from the source revision).
- Declared dependency aliases: none. Preserve a checked lock and the configured shared cache.
- Read `wang.toml`, `src/lib.wang`, and `README.md` before implementing a consumer; exact signatures and limitations live there. Relative imports are case-sensitive.
- For a new consumer, the named-ref descriptor is `mail = { git = "https://github.com/neko233-com/wang-mail", branch = "main" }` under `[dependencies]`. Verify the resolved commit against the source you reviewed and retain its exact lock. Import with `import mail;`. Do not silently update an existing lock.

## Choose the API

`BuildMessage`, `DotStuff`, `ParseReply`, `SmtpSend`, `SmtpSendAuth`

- Prepare MIME text and UTF-8 subject before transport; check reply/result for each operation. Use ephemeral local SMTP mocks and synthetic data.

## Boundaries

- Plaintext SMTP only; never send real credentials over it. No TLS/STARTTLS; do not send mail without explicit authorization.

## Local validation

- Start with `wang check .`; run only the affected existing test group(s): `tests/Mail.test.wang`.
- Example from repo root: `wang test tests/Mail.test.wang --strict -j 1` and `wang test tests/Mail.test.wang --strict --native -j 1`. These are commands, not new verification receipts. Use only the changed test group during development; use explicit synthetic/local service fixtures and remove only owned scratch processes/files.
- If the checked compiler or dependency rejects older syntax, migrate intentionally with tests; never disable ownership to hide a diagnostic. Do not claim TLS, live service, platform or production acceptance beyond actual evidence.
