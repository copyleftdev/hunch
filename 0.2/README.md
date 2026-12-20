# Hunch Draft 0.2

![One billing record at 90% confidence: a 92.5% cutoff triggers review, while a 90% cutoff passes by equality.](../brand/replay.svg)

Start with [the contract](SPECIFICATION.md). The [recipe](examples/route.json) is shareable. The [record](examples/record.json) and [intended evidence](examples/evidence.json) are separate synthetic inputs. The selected queue is billing, but supplied confidence 0.90 is below 0.925. Expect `["review",1]`, not a pass based on the 0.95 winning probability.

## Changes and scope

The version marker is `0.2`. Do not relabel old data without validating it. This draft incorporates the H16 distinction between absent observations and malformed records and verifies assets on both sides of request mismatches. HUN-006 now specifies binary64 round-trip behavior, including negative zero. The draft does not choose a binary storage format.

Use `recipe.schema.json`, `record.schema.json`, `evidence.schema.json` and `policy.schema.json` independently with JSON Schema 2020-12. Run strict wire decoding first. Then check cross-references, type and capability agreement, uniqueness by ID, request identity, distribution order and sums, score range and asset integrity. Schema success alone cannot establish a valid replay.

## Suite 0.2.1

This fixture-only correction restores the complete Base64 payloads for `duplicate`, `bom`, `surrogate` and `overflow`. The previous checker mistook broken wrappers for valid rejection tests. Decode wrappers strictly before testing reader behavior. The wire profile remains 0.2.

- `conformance/policy.json`: array of `[id, table, slots, expected]`.
- `conformance/numbers.json`: array of `[id, raw JSON token as text, expected bits]`. Bits are 16 lowercase big-endian hex digits or null for rejection. For valid tokens, producers must also serialize the decoded value and verify the same bits after decoding.
- `conformance/playbook.jsonl`: one `[id, recipe, record, intended evidence, assets, expected]` per line. A recipe wrapper with the sole key `wire64` means decode its standard base64 value and feed those exact bytes to the recipe decoder. Assets map digest to standard base64 bytes. Null expected result means invalid. Do not pass expectations or IDs to readers.

Follow the [setup instructions](../README.md) and run `python ../tools/check.py` from this directory. The checker derives from the earlier Python reader. It tests a subset of the contract and does not certify other implementations.
