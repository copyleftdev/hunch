# Draft 0.1 clarification candidate (H16)

This supplement leaves the blind-test text intact. It does not change the wire version. Proposed rules for the flattened playbook reader:

- HUN-001/005/011: A supplied record MUST contain both `request` and `answers` objects. Absence or null of either member is invalid. An unavailable observation is distinct from a malformed record: no observation available to the host, or a missing required answer inside a valid answers map, is incomplete unless invalid data is present. File I/O errors are outside this profile.
- HUN-003/005/011: Validate intended and recorded evidence against their respective declarations, even across mismatches. For every referenced PNG digest on either side, verify any bytes supplied by the host for that digest. Corrupt bytes are invalid even if another asset is missing or the requests differ. Absent bytes are incomplete. Ignore unrelated assets. Use only the host's scoped asset store. A reader MAY reuse verification for identical digests in an immutable snapshot.
- HUN-003/008: Every declared input is required, even if no question uses it. Missing entries are incomplete. Validate all bindings; only slots referenced by rules require answers. Validate all supplied answers.
- HUN-007/010: A selected choice MUST belong to the option set. A nonempty rule literal outside that set is legal and cannot match. Authoring tools SHOULD warn about such rules.

## Rationale and review

A missing request inside a supplied record prevents provenance checks. Calling it incomplete would hide a producer error. Checking intended assets alone lets corrupt recorded bytes escape validation. Both decisions follow validation before completeness, not a vote among readers. They change two Python outcomes from incomplete to invalid, never to a decision.

Interoperability: compare the two divergent cases with explicit expectations. Workload: validation costs at most one read per distinct available digest with snapshot caching. Separation: the host supplies bytes; no network lookup. Correctness: malformed beats missing regardless of traversal order. Extensibility: no new fields or version alias. Usability: reject broken records, warn on unreachable literals without breaking shared policies. Keep provisional until producer/consumer and migration tests exist.
