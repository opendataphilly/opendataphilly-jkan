
## How to Contribute
- Take a look at our [issues](https://github.com/azavea/opendataphilly-jkan/issues) to get started. Additionally there are [good first issues](https://github.com/azavea/opendataphilly-jkan/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) for newcomers to get acquainted with the codebase.
- Workflows for forking repository and creating pull requests:
    - [Fork](https://docs.github.com/en/get-started/quickstart/fork-a-repo#forking-a-repository)
    - [Create a Pull Request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork)
- Our policy is that contributors can use whatever tools they would like to craft their contributions, but there must be a human in the loop. Contributors must read and review all AI (Artificial Intelligence) / Large Language Model (LLM)-generated code or text before they ask other project members to review it. The contributor is always the author and is fully accountable for their contributions. Contributors should be sufficiently confident that the contribution is high enough quality that asking for a review is a good use of scarce maintainer time, and they should be able to answer questions about their work during review.

- JavaScript: use standard browser APIs rather than jQuery or utility libraries, and don't add runtime dependencies to `package.json`. Load page-specific libraries from a pinned CDN URL instead (see [JavaScript](docs/architecture.md#javascript)). Rebuild with `npm run build` and commit `scripts/dist`.

- For additional JKAN architecture information, please see the [Architecture](https://github.com/opendataphilly/opendataphilly-jkan/blob/main/docs/architecture.md) page in the docs.
