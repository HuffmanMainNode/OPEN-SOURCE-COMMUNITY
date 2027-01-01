# Data Dictionary
## Common record fields
- id: immutable, unique identifier within its record class.
- status: controlled lifecycle value defined by the matching schema.
- owner_role: accountable role, not necessarily a named person.
- repository: canonical repository URL.
- commit: immutable source commit SHA associated with the observation.
- observed_on: timezone-qualified timestamp for evidence collection.
- limitations: known gaps, uncertainty and non-covered conditions.
- evidence_urls: links to non-sensitive artifacts or supporting records.

## Provenance
A record should make clear who or what produced it, when, from which repository revision, under which environment and by what procedure. A URL alone is not provenance if the linked content can change.

## Privacy
Do not store personal contact details, private identifiers, access tokens, credentials, raw sensitive logs or private security findings in shared registries. Use public role labels and safe references instead.

## Schema evolution
Do not silently repurpose a field. Add optional fields in a minor-compatible change; use a major version when existing consumers must change. Keep examples synchronized with schemas and run validation before merging.
