# Community Data Pack
Version 1.0.0 | Initial baseline | Owner: community maintainers

This pack supplies human-readable procedures and machine-readable records for community coordination. It does not replace project-owned issue trackers, source trees, release metadata or security policies.

## Contents
- registries/: projects, workstreams, roles and labels
- schemas/: JSON Schema contracts for task, evidence, research and decision records
- templates/: task, research, decision and review templates
- examples/: illustrative JSON records (not claims of completed work)
- standards/: status, maturity, identifier and data dictionary rules
- operations/: triage, release readiness and continuity
- security/: security policy and threat model
- automation/: agent contract, resource policy and first vertical slice

## Data rules
1. JSON must be valid UTF-8 and conform to its declared schema.
2. Records use stable IDs, explicit status, responsible role and update date.
3. Dates use ISO 8601; timestamps include timezone and preferably UTC.
4. Verify repository status at its canonical source before changing maturity claims.
5. Never store secrets, personal data or sensitive vulnerability details here.
6. Use null or unknown for unavailable values; never fabricate.
7. Keep provenance: repository URL, immutable commit SHA, environment and exact validation procedure.
8. Automation is not execution authority. Agents must obey explicit scope, permissions and human approval gates.

## Versioning
MAJOR = incompatible schema/policy change; MINOR = backward-compatible addition; PATCH = clarification or correction.

## Validation

Run the maintained validator from the repository root on Linux or Windows:

```sh
python -m pip install --disable-pip-version-check jsonschema==4.23.0
python scripts/validate_data_pack.py
```

The validator parses every JSON file, meta-validates the four Draft 2020-12 schemas, validates all four examples against their matching schemas, checks registry IDs and labels for uniqueness, validates project URLs, and verifies workstream-to-project references. CI runs this check on Linux and Windows. Syntax/schema validity does not prove factual accuracy; maintainers must still verify linked repository status and evidence.
