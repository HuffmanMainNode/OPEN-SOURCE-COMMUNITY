# Evidence and Reproducibility

Technical claims should be traceable to evidence.

## Minimum evidence record

Record:

- Repository and exact commit SHA.
- Date and environment (OS, architecture, toolchain and relevant versions).
- Exact commands or procedure.
- Expected and observed results.
- Test output or artifact references.
- Known limitations and deviations.

## Status vocabulary

- **Planned:** described but not implemented.
- **In progress:** implementation has begun but acceptance criteria are not met.
- **Implemented:** code or documentation exists for the stated scope.
- **Validated:** defined checks were run and passed in the recorded environment.
- **Released:** a versioned artifact or release was published.

These terms are not interchangeable. Passing CI does not establish production readiness, security, performance or completeness outside the tested scope.

## Handling sensitive evidence

Redact secrets, credentials, personal data and third-party confidential material. Do not publish exploit details for an unresolved vulnerability. Preserve enough non-sensitive metadata for maintainers to reproduce the finding safely.
