# Contributing

Thank you for contributing to the HuffmanMainNode open-source campaign.

## Before opening work

- Identify the canonical repository and check for existing issues or pull requests.
- For substantial changes, open or comment on an issue with scope and acceptance criteria.
- Keep one pull request focused on one coherent change.
- Do not create duplicate infrastructure when an existing project owns that responsibility.

## Pull request requirements

Include:

- **Purpose:** the problem being solved.
- **Scope:** files, components and behavior changed.
- **Validation:** exact commands and actual results.
- **Evidence:** logs, test output or reproducible steps where appropriate.
- **Risk:** compatibility, security and operational considerations.
- **Limitations:** what is not implemented or not yet verified.

Never report a test as passing unless it was run and passed. Distinguish planned work, partial implementation and verified behavior.

## Engineering expectations

- Prefer small, reviewable changes.
- Add tests for behavior changes and regression fixes.
- Avoid unnecessary runtime dependencies.
- Preserve Linux and Windows CI support; do not add macOS runners unless project maintainers explicitly request the change.
- Document setup, configuration, failure modes and rollback where relevant.
- Do not commit generated secrets, credentials, private keys, personal data or local environment files.

## Review

Maintainers may request changes, additional tests or evidence. Approval is based on correctness, maintainability, security and scope—not contributor status, token ownership or payment.
