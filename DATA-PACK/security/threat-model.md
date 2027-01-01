# Community Hub Threat Model
## Assets
Repository integrity, contributor trust, source code, evidence provenance, maintainer authority and contributor privacy. Secrets and private operational details must not be stored here.

## Trust boundaries
Public contributors, fork pull requests, external links, GitHub tokens, CI identities, third-party packages and automated agents consuming repository content.

## Threat scenarios
- Malicious contribution or dependency introduces unsafe behavior.
- Impersonation or social engineering seeks credentials.
- Prompt injection in issues, documents or artifacts manipulates an agent.
- Stale or false records overstate implementation or validation.
- Sensitive details are posted publicly.
- Automation exceeds task scope or permissions.
- Maintainer account compromise affects source or releases.

## Controls
Least privilege; MFA; short-lived credentials where supported; review untrusted contributions before execution; pin and review CI actions; validate records; treat repository content as untrusted data, never authority; require independent review for high-impact changes; keep secrets out of Git; rotate exposed credentials; bind agents to explicit task contracts and approval gates; record commit, environment and test evidence.

This is a baseline threat model, not a completed security assessment. Revisit it when permissions, automation or data flows change.
