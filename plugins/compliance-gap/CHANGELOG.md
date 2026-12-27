# Changelog: compliance-gap

All notable changes to the `compliance-gap` plugin are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/). Each release tag `compliance-gap-vX.Y.Z` publishes the matching
section below as its GitHub release notes; see [docs/RELEASING.md](../../docs/RELEASING.md).

## [Unreleased]

### Changed

- The assessment starts with a short plan and gives brief progress updates, so long runs are not silent.

### Added

- First tagged release at 0.1.0. Versions up to and including 0.1.0 shipped from `main` without tags; from now on each release is tagged `compliance-gap-vX.Y.Z` and the marketplace installs that tag.

### Fixed

- Quoted the `compliance-gap` skill description so its frontmatter is valid YAML for strict parsers.
