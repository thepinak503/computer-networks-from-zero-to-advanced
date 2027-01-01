# Changelog — Computer Networks: Zero to Advanced

> **Format**: Based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)  
> **Versioning**: [Semantic Versioning](https://semver.org/) — MAJOR.MINOR.PATCH  
> **Categories**: Added, Changed, Deprecated, Removed, Fixed, Security  

---

## [Unreleased] — Development Branch

### Added
- Initial repository structure with 18 modules
- Core documentation files: LICENSE, CONTRIBUTING.md, ROADMAP.md, REFERENCES.md, GLOSSARY.md, CHANGELOG.md, .gitignore
- README.md with project overview, philosophy, and navigation

---

## [0.1.0] — 2024-01-15

### Added
- **Project Foundation**
  - MIT License
  - Contribution guidelines for textbook-quality content
  - Comprehensive roadmap with 18 modules and ~150 topics
  - RFC and standards reference library (200+ entries)
  - Technical glossary with 200+ terms
  - Repository structure per specification

- **Documentation Infrastructure**
  - Module directory structure (00-17)
  - Shared directories: `end-to-end-journeys/`, `diagrams/`, `packet-examples/`, `labs/`, `resources/`
  - README.md with navigation, syllabus, and quick start guide

---

## Version History Template

### [MAJOR.MINOR.PATCH] — YYYY-MM-DD

#### Added
- New modules, topics, diagrams, packet captures, labs
- New RFC references, glossary terms, cross-references
- New features: translations, export formats, interactive elements

#### Changed
- Rewritten explanations for clarity
- Updated diagrams (Mermaid syntax improvements)
- Corrected technical inaccuracies
- Improved analogies, examples, packet breakdowns
- Restructured content for better flow

#### Deprecated
- Outdated explanations marked for removal
- Superseded RFC references (with migration notes)

#### Removed
- Deleted content (with reason)
- Obsolete diagrams or examples

#### Fixed
- Typos, broken links, formatting issues
- Incorrect RFC citations
- Diagram rendering problems
- Cross-reference errors

#### Security
- Security-related content corrections
- Vulnerability disclosure updates
- Best practice updates

---

## Release Checklist

Before tagging a release:

- [ ] All modules in release scope have ✅ Complete status in ROADMAP.md
- [ ] CHANGELOG.md updated with all changes since last release
- [ ] Version bumped in README.md badges (if applicable)
- [ ] All cross-references validated (no broken links)
- [ ] Mermaid diagrams render correctly on GitHub
- [ ] Glossary includes all new terms from release
- [ ] REFERENCES.md includes all new RFCs/standards cited
- [ ] Packet captures in `packet-examples/` have accompanying READMEs
- [ ] Lab exercises in `labs/` are tested and documented
- [ ] Git tag created: `git tag -a vX.Y.Z -m "Release vX.Y.Z"`
- [ ] GitHub Release created with changelog summary

---

## Semantic Versioning Guide

| Version Change | When |
|----------------|------|
| **MAJOR** (X.0.0) | Structural reorganization, module additions/removals, breaking changes to navigation or content model |
| **MINOR** (X.Y.0) | New modules completed, significant content additions, new features (translations, exports) |
| **PATCH** (X.Y.Z) | Bug fixes, typo corrections, diagram updates, reference updates, minor clarifications |

### Examples

- `0.1.0` → `0.2.0`: Module 00 completed (minor — new content)
- `0.2.0` → `0.2.1`: Fixed broken links in Module 00 (patch)
- `0.9.0` → `1.0.0`: All 18 modules complete, PDF export ready (major — v1.0 milestone)

---

## Module Completion Tracking

| Version | Modules Completed | Topics Completed | Notes |
|---------|-------------------|------------------|-------|
| 0.1.0 | 0/18 | 0/~150 | Initial structure only |
| 0.2.0 | — | — | Target: Module 00 |
| 0.3.0 | — | — | Target: Module 01 |
| 0.4.0 | — | — | Target: Module 02 |
| 0.5.0 | — | — | Target: Module 03 |
| 0.6.0 | — | — | Target: Module 04 |
| 0.7.0 | — | — | Target: Module 05 |
| 0.8.0 | — | — | Target: Module 06 |
| 0.9.0 | — | — | Target: Module 07 |
| 1.0.0 | 18/18 | ~150/~150 | Full curriculum complete |

---

## Contributor Recognition

### v0.1.0 — Foundation
- **Pinak** — Project initialization, architecture, core documentation

*Add your name when you contribute to a release!*

---

## Migration Notes

### Upgrading from Pre-1.0

Pre-1.0 versions (0.x.y) may have breaking changes:
- Module numbering/ordering may shift
- Cross-reference paths may change
- Glossary terms may be consolidated
- Diagram standards may evolve

**Always check ROADMAP.md for current structure before linking.**

---

## Links

- [Keep a Changelog](https://keepachangelog.com/)
- [Semantic Versioning](https://semver.org/)
- [GitHub Releases](https://github.com/pinak/computer-networks-from-zero-to-advanced/releases)
- [ROADMAP.md](ROADMAP.md) — Current progress
- [REFERENCES.md](REFERENCES.md) — RFC/standards index
- [GLOSSARY.md](GLOSSARY.md) — Term definitions