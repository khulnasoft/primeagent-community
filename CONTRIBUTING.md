# Contributing

Thanks for contributing to the community-curated PrimeAgent repository!

## What belongs here

- **`devenv/`** — development environment recipes (devcontainer, Docker,
  compose files) that get a contributor productive quickly.
- **`utilities/`** — small, focused helper scripts (< ~200 lines each).
- **`configuration/`** — self-contained sample apps that configure
  PrimeAgent agents/workflows programmatically.

## Requirements for new content

Every contribution must:

1. **Run against the latest PrimeAgent release** (check
   [PrimeAgent releases](https://github.com/khulnasoft/PrimeAgent/releases)).
2. Include a **README.md** with prerequisites and step-by-step usage.
3. Include a **`.env.example`** documenting every required environment
   variable — never commit real secrets.
4. Pin dependencies (`requirements.txt` with versions, `package.json`
   without `*` ranges where possible).
5. Pass the repo's `validate` workflow (shell syntax, Python compile).

## How to submit

1. Fork this repo, create a branch, and open a PR.
2. Keep PRs focused — one sample or utility per PR.
3. Fill in the PR template; link any related PrimeAgent issue or community
   discussion.

## Reporting issues

- Bug in a sample → open an issue with the sample path and PrimeAgent
  version.
- Feature request → use the *Request a sample* issue template.
- Share your own setup → use the *Share your setup* issue template.
