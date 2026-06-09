# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Bilingual README (English + Chinese)
- `CONTRIBUTING.md` with contribution guidelines
- `requirements.txt` for dependency declaration
- `schemas/prompts/README.md` as a navigation guide for prompt templates
- Context notes to example files

### Changed
- Rewrote README.md: concise bilingual project card
- Simplified `schemas/LUMENWIKI.md` into a pure instruction-style LLM protocol
- Removed duplicated content across docs/, README, and LUMENWIKI.md
- FAQ now links to authoritative sources instead of repeating content
- Fixed `init_vault.py` schema path default to be relative to script location

### Removed
- `templates/vault/` placeholder directory (unused)

## [0.1.0] - 2026-06-09

### Added
- Initial project structure with four-layer knowledge compilation system
- Five commands: Ingest, Query, Emerge, Review, Lint
- Personal Impact Factor scoring system
- Project-driven workspace with kanban board
- Python automation scripts (`skills/`)
- Detailed prompt templates (`schemas/prompts/`)
- Page templates for Sources, Concepts, Synthesis, and Experiments
- Example pages demonstrating full workflow
- Architecture, workflow, and FAQ documentation
- MIT License
