# primeagent-community

Community-curated development environments, utilities, and configuration
samples for [KhulnaSoft PrimeAgent](https://github.com/khulnasoft/PrimeAgent).

Everything here is **copy-paste ready**: open a dev environment in one click,
run a helper script, or adapt a configuration sample to your own agents.

## Contents

| Directory | What's inside |
|---|---|
| [`devenv/`](devenv/) | Development environment recipes — devcontainer, Dockerfile, docker-compose — with PrimeAgent tooling preinstalled |
| [`utilities/`](utilities/) | Helper scripts for everyday PrimeAgent work (doctor checks, log inspection, project scaffolding) |
| [`configuration/`](configuration/) | Sample applications configuring PrimeAgent agents and workflows programmatically via the REST API |

## Quick start

1. **Environment** — open [`devenv/`](devenv/) in VS Code Codespaces or a
   Dev Container; see [`devenv/README.md`](devenv/README.md).
2. **Utilities** — run `utilities/agent-doctor` to verify your setup.
3. **Samples** — pick a sample under [`configuration/`](configuration/) and
   follow its README.

## Contributing

Samples must run against the latest PrimeAgent release and include a
`.env.example` and a README with prerequisites and steps — see
[CONTRIBUTING.md](CONTRIBUTING.md). Questions and ideas belong in the
[community discussions](https://github.com/khulnasoft/community/discussions)
or on [khulnasoft.community](https://khulnasoft.community).

## License

MIT — see [LICENSE](LICENSE).
