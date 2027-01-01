# Pull Request Review Checklist
## Scope and correctness
- [ ] Matches issue and acceptance criteria.
- [ ] No unrelated changes.
- [ ] Error handling and edge cases addressed.
- [ ] Compatibility and migration effects understood.

## Testing and evidence
- [ ] Tests cover changed behavior and regressions.
- [ ] Exact commands and actual results recorded.
- [ ] CI corresponds to reviewed commit.
- [ ] Claims do not exceed tested scope.

## Security and privacy
- [ ] No secrets, credentials, keys or personal data.
- [ ] Inputs validated at trust boundaries.
- [ ] Permissions follow least privilege.
- [ ] Network, subprocess and file writes justified.
- [ ] Sensitive findings handled privately.

## Maintainability
- [ ] Docs and examples updated.
- [ ] Dependencies justified.
- [ ] Logs avoid sensitive values.
- [ ] Failure and rollback behavior clear.

Outcome: approve / request changes / comment  
Reviewer: [role or handle] | Commit: [full SHA] | Notes: [details]
