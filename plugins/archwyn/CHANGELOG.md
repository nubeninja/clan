# Changelog: archwyn

All notable changes to the `archwyn` plugin are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/). Each release tag `archwyn-vX.Y.Z` publishes the matching
section below as its GitHub release notes; see [docs/RELEASING.md](../../docs/RELEASING.md).

## [Unreleased]

### Changed

- `project-context.md` is created only when the user asked for files or a multi-step engagement, or agrees to it, instead of on every first substantial answer.
- Research has a stopping point: check only the facts the recommendation depends on, and answer once each has a good source.
- Consulting rule 1, the "ask before writing" rule and `/archwyn:design`: answer in full with labelled assumptions, and ask first only when no design is possible without the answer.
- Reference reading now follows the routing table row that matches the request, instead of a limit of 1 or 2 files that the table contradicted.
- Designs that replace or move a live system include a cutover table with a rollback for each workload, and Kubernetes platform designs include a version upgrade table with one row per cluster.
- Hybrid designs must include a DNS resolution table that covers both directions (on-prem to cloud and cloud to on-prem) for every cloud in scope.
- The skill description now leads with architecture reviews, so a pasted architecture with "review this" should load archwyn.
- Evals: added `eks-mixed-trust-platform` (payments, customer-supplied code, exhausted IP space, a three-person team) and `routing-terraform-plan`. Parked `eks-multi-team-platform`, which the model passes without the plugin.
- Standard and Quick answers now stand alone in the reply instead of moving the design into a file, and the "ask before writing" rule no longer stops at questions when a design is possible.

### Added

- First tagged release at 1.0.2. Versions up to and including 1.0.2 shipped from `main` without tags; from now on each release is tagged `archwyn-vX.Y.Z` and the marketplace installs that tag.

### Changed

- Removed three lines from `CLAUDE.md` that repeated the root `CLAUDE.md` or `.gitignore`.
