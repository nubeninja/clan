# Changelog: container-hardening

All notable changes to the `container-hardening` plugin are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/). Each release tag `container-hardening-vX.Y.Z` publishes the matching
section below as its GitHub release notes; see [docs/RELEASING.md](../../docs/RELEASING.md).

## [Unreleased]

### Changed

- Review requests no longer edit files; edits happen only when the user asks to fix, harden or write them, and extra changes are suggested instead.
- The output now lists every changed file and anything that failed, was assumed, or was not read or tested.

### Added

- First tagged release at 0.1.0. Versions up to and including 0.1.0 shipped from `main` without tags; from now on each release is tagged `container-hardening-vX.Y.Z` and the marketplace installs that tag.
