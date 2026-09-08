# Contributing

Thanks for helping. These repositories are derived from software we run in production, so changes are reviewed against that production behavior.

## Before you open a pull request

1. Open an issue first for anything beyond a typo or a one-line fix, so we can agree on the change.
2. Run the test suite (`pytest -q` or `npm test`) and the public-pattern test; both must pass.
3. Keep the change focused. One concern per pull request.
4. Do not add telemetry, network calls to new hosts, or credentials handling that writes to disk.

## Style

Plain language in docs, no em dashes. Code follows the file it lives in. Tests for every behavior change.

## License

By contributing you agree your contribution is licensed under the repository's MIT license.
