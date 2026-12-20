# Contributing to Hunch

For a discrepancy, cite the draft, requirement ID and fixture ID. Include a minimal synthetic case with the expected result, actual result and reader version. Distinguish an invalid record from an incomplete replay.

For a change to semantics, open a proposal first. Explain who needs it, compatibility with existing readers, migration, validation order, storage costs, transport independence and what remains the host’s responsibility. Supply a positive example and a rejection or boundary case. Keep older profiles intact. A fixture repair can revise the suite without revising the wire version.

Run the [checks](README.md) before submitting. For site changes, test mobile and desktop, reduced motion and keyboard navigation. At 90% the demo should pass; one increment higher should trigger review.

Submit only material you can contribute under Apache-2.0. Never include private records or credentials. See [security guidance](SECURITY.md).

## Maintainers

Use a project repository with default branch `main`. Select GitHub Actions in Settings → Pages. Protect the github-pages environment and enable private vulnerability reporting. Pull requests and pushes to main run the checks. To publish, manually run Check Hunch from main. Only the companion HTML and two SVGs are needed on Pages; document links point to GitHub. For a custom domain, set `override` in `index.html` to the HTTPS repository URL first. Verify the live page and repository links after deployment.
