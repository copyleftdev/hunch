# Draft review: 0.2

Internal assessment, not external endorsement. The [H16 proposal](../H16-CLARIFICATIONS.md) and H17 exchange experiment motivate these decisions. H16 tested ambiguity handling, H17 tested exchange on the earlier profile. Neither qualifies 0.2 readers.

| Perspective | Decision and remaining test |
|---|---|
| Interoperability | HUN-006/013: require bit preservation, not identical JSON text. Re-run the nine producer/reader pairs with 0.2 before promotion. |
| Storage | HUN-003: verify both requests, not only the intended one. A snapshot cache can avoid rereading identical assets. Benchmark distinct digest cost on larger batches. |
| Separation | HUN-005/012: distinguish unavailable observations from malformed records. Keep transport errors and host authorization outside replay. |
| Correctness | HUN-011: invalid outranks incomplete. Test absent-request, png-other-record-corrupt and png-missing together. Unknown choice literals never match. |
| Extensibility | HUN-002: exact dispatch rather than silent minor upgrade. version-0.1 and version-0.3 test rejection, not migration. |
| Usability | HUN-001/008/014: separate schemas and runnable vectors replace policy-only structural checks. A dangling unused binding remains invalid, a missing unused answer is allowed. |

Compatibility cost: older readers reject the new marker. The two H16 differences change incomplete to invalid for readers that took the original Python interpretation. HUN-006 requires serializers that retain signed zero. No custom container or registry is required.
