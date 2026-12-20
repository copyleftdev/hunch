"""Offline subset checker. Run without -O."""

import base64
import json
import struct
from pathlib import Path
from tempfile import TemporaryDirectory

from jsonschema import Draft202012Validator as Validator
import reader

S = Path(__file__).resolve().parent.parent / "0.2"
C = S / "conformance"


def load(p):
    return json.loads(p.read_bytes())


def main():
    if not __debug__:
        raise RuntimeError("checks require assertions")
    vectors = [
        json.loads(line) for line in (C / "playbook.jsonl").read_text().splitlines()
    ]
    policy = load(C / "policy.json")
    numbers = load(C / "numbers.json")
    assert (len(policy), len(numbers), len(vectors)) == (12, 11, 44)
    for group in (vectors, policy, numbers):
        assert group and len({v[0] for v in group}) == len(group)
    for name, table, data, want in policy:
        assert reader.policy(table, data) == want, name
    for name, token, want in numbers:
        try:
            value = reader.decode(token.encode())
            got = struct.pack(">d", value).hex()
        except ValueError:
            got = None
        assert got == want, name
    for name, r, o, e, assets, want in vectors:
        with TemporaryDirectory() as folder:
            folder = Path(folder)
            for key, b64 in assets.items():
                assert len(key) == 64 and all(c in "0123456789abcdef" for c in key)
                (folder / key).write_bytes(base64.b64decode(b64, validate=True))
            # A broken fixture envelope is a suite error, not a reader rejection.
            wire = base64.b64decode(r["wire64"], validate=True) if "wire64" in r else None
            try:
                if wire is not None:
                    r = reader.decode(wire)
                got = reader.replay(r, o, e, folder)
            except ValueError:
                got = None
            assert got == want, (name, got, want)
    for filename in ["policy", "recipe", "record", "evidence"]:
        schema = load(S / (filename + ".schema.json"))
        Validator.check_schema(schema)
        v = Validator(schema)
        if filename == "policy":
            for name, table, _, _ in policy:
                assert v.is_valid(table) == (name not in ("bad-late", "unknown")), name
            continue
        index = ["id", "recipe", "record", "evidence"].index(filename)
        assert (
            load(S / "examples" / ("route.json" if index == 1 else filename + ".json"))
            == vectors[0][index]
        )
        for row in vectors:
            if row[-1] is not None:
                v.validate(row[index])
        assert not v.is_valid({"unexpected": True})
        for row in vectors:
            if (
                row[0]
                in {
                    1: {"operator", "wrong-binding", "version-0.1", "version-0.3"},
                    2: {
                        "absent-request",
                        "partial-answer",
                        "bool",
                        "null-request",
                        "absent-answers",
                    },
                    3: set(),
                }[index]
            ):
                assert not v.is_valid(row[index]), row[0]
    print(
        "policy",
        len(policy),
        "numbers",
        len(numbers),
        "playbook",
        len(vectors),
        "total",
        sum(map(len, [policy, numbers, vectors])),
        "schemas OK",
    )


if __name__ == "__main__":
    main()
