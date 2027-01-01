# First Integrated Development-Team Vertical Slice
## Goal
Demonstrate one auditable task moving through research, implementation, independent review, automated tests and evidence capture.

## Flow
1. Intake: validate task contract and assign stable ID.
2. Research: gather authorized sources and record scoped findings.
3. Implementation: make a minimal change in an isolated workspace.
4. Review: separate reviewer checks correctness, scope, security and evidence.
5. Validation: run tests against the exact candidate commit.
6. Receipt: link task, source commit, review, test output and limitations.
7. Closure: human maintainer accepts or rejects.

## Acceptance
Same task ID across stages; explicit worker identities and permissions; no silent scope expansion; independent review; failed tests block verified status; reproducible secret-free receipts; human approval for merge and release.

This is a specification, not a claim that a scheduler, distributed runtime or autonomous development team is already implemented.
