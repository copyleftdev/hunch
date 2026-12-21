![Hunch: The shape of a decision](brand/banner.svg)

# Hunch · Portable AI decision playbooks

**Why build the same AI decision twice?** Hunch is an open specification and package ecosystem for sharing AI decision playbooks across applications and programming languages.

[Explore playbooks](https://copyleftdev.github.io/hunch-registry/) · [Try the interactive example](https://copyleftdev.github.io/hunch/#policy) · [Install the CLI](https://github.com/copyleftdev/hunch-cli#install-the-release) · [Publish your own](https://copyleftdev.github.io/hunch/publish-playbooks/)

## Why Hunch?

You've worked out what to ask Jev, which answers matter and when a human should intervene. How do you share that work with a developer who uses a different stack?

You could send them your application. Or you could send them a Hunch.

A playbook describes the questions, required evidence and rules for interpreting an answer. Other developers can inspect it, try supplied examples, pin a release or fork the source under its license. Your application keeps control of execution.

| Share in the playbook | Keep private |
| --- | --- |
| Questions and supported answers | Customer records and request logs |
| Review rules and thresholds | Credentials and application internals |
| Synthetic examples and expected outcomes | Real evidence and recorded judgments |

## Try an existing playbook

Install the [standalone alpha CLI](https://github.com/copyleftdev/hunch-cli#install-the-release) and authenticate GitHub CLI with `gh auth login` for GitHub downloads. Search by task, then try a release without adding it to a project:

```sh
hunch search security --public
hunch try copyleftdev/hunch-owasp-triage@1.0.0
```

This [security playbook](https://github.com/copyleftdev/hunch-owasp-triage/tree/v1.0.0) classifies existing findings. It doesn't scan targets. The CLI replays synthetic examples without calling a model. In a new, empty directory:

```sh
hunch init --project
hunch add copyleftdev/hunch-owasp-triage@1.0.0
```

Commit `hunch.project.json` and `hunch.lock` together. Run `hunch install` to restore the pinned dependencies. [Installation guide](https://copyleftdev.github.io/hunch/install-playbooks/)

## Where to start

| I want to… | Start here |
| --- | --- |
| Find a playbook or run a catalog | [Registry](https://copyleftdev.github.io/hunch-registry/) · [Indexer](https://github.com/copyleftdev/hunch-registry) |
| Adapt an existing decision | [Support Route](https://github.com/copyleftdev/hunch-support-route) · [Caption Gap](https://github.com/copyleftdev/hunch-caption-gap) · [Doc Drift](https://github.com/copyleftdev/hunch-doc-drift) |
| Check policy boundaries | [CLI tests and author expectations](https://github.com/copyleftdev/hunch-cli#test-confidence-boundaries) |
| Measure a cutoff change on labeled Jev answers | [Jev Decision Lab](https://github.com/copyleftdev/jev-decision-lab), a separate offline exercise |
| Publish from my GitHub account | [Author template](https://github.com/copyleftdev/hunch-template) · [Publishing guide](https://copyleftdev.github.io/hunch/publish-playbooks/) |

## Implement the specification

This repository contains the experimental draft, schemas, conformance suite and example reader. The CLI and registry live in separate repositories. A compatible reader can replay a policy on matching recorded answers without repeating inference. A fresh model call need not return the same answer.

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
