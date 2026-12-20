![Hunch: The shape of a decision](brand/banner.svg)

# Hunch

Hunch is an experimental specification for sharing a decision recipe separately from its evidence. You can change a rule and replay a matching recorded judgment without calling the model again.

[Draft 0.2](0.2/SPECIFICATION.md) · [Schemas and suite 0.2.1](0.2/README.md) · [Design notes](0.2/REVIEW.md) · [Contributing](CONTRIBUTING.md)

## Replay one decision

From the repository root with Python 3.14, run:

```sh
python tools/reader.py 0.2/examples/route.json 0.2/examples/record.json 0.2/examples/evidence.json
```

The synthetic ticket goes to billing with 95% selected probability and 90% confidence. The policy tests **confidence**. At a cutoff of 92.5%, the reader prints `["review",1]`. Change the cutoff in a copy of the recipe to `0.90` and use that copy as the first argument. Equality falls through to `["pass",2]`.

Open `index.html` locally for the interactive version. No API key or server is needed. A decision label never grants permission to act.

## Check a reader

The example reader uses the Python standard library. The test runner also checks four JSON schemas. To run it on a POSIX system:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: --require-hashes -r requirements.txt
python tools/check.py
```

Expect 12 policy, 11 number and 44 playbook cases. Use the [fixture layout](0.2/README.md) to test another implementation. The contract takes precedence over the example code. There is no required binary container.

## Scope

Nineteen internal experiments informed this draft. In the last one, Python, Rust and TypeScript readers agreed with three manually translated decision gates across 140 cases per reader. These included synthetic boundary tests and repeated observations with different cutoffs. The experiment did not test entire applications or establish independent certification. This repository includes the synthetic conformance suite, not the research datasets or third-party recipes.

[Apache License 2.0](LICENSE) · [Security and privacy](SECURITY.md) · [Visual identity](brand/README.md)
