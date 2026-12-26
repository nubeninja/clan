# Changelog: archwyn

All notable changes to the `archwyn` plugin are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/). Each release tag `archwyn-vX.Y.Z` publishes the matching
section below as its GitHub release notes; see [docs/RELEASING.md](../../docs/RELEASING.md).

## [Unreleased]

### Changed

- `project-context.md` is created only when the user asked for files or a multi-step engagement, or agrees to it, instead of on every first substantial answer.
- Research has a stopping point: check only the facts the recommendation depends on, and answer once each has a good source.

### Added

- First tagged release at 1.0.2. Versions up to and including 1.0.2 shipped from `main` without tags; from now on each release is tagged `archwyn-vX.Y.Z` and the marketplace installs that tag.
