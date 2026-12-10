# OpenLearn AI

OpenLearn AI is an experimental, open-source toolkit for designing practical learning experiences with lightweight AI support.

It brings together reusable curriculum-planning templates, challenge-based project briefs, assessment rubrics, and a small local learning assistant. The initial release is deliberately framework-light: the core examples run on Python's standard library, so educators and contributors can inspect and adapt them without a hosted service or API key.

> **Project status:** early-stage starter project. The repository is newly created; it does not yet have an established user base, validated learning outcomes, or production deployments. Examples and datasets are illustrative, not research findings.

## What is included

- **Curriculum design:** learning-outcome maps, module plans, and backwards-design helpers.
- **Learning assistant:** a local command-line helper that retrieves relevant passages from a small knowledge base and drafts grounded responses with source references.
- **Assessment tools:** rubric scoring with transparent criteria and actionable feedback.
- **Industry projects:** challenge brief templates for authentic, partner-led learning.
- **Sample data:** small synthetic course and project records for demonstrations.
- **Documentation:** setup, responsible-use guidance, and contribution instructions.

## Quick start

Requires Python 3.10+.

```bash
git clone https://github.com/aditya0079/openlearn-ai.git
cd openlearn-ai
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -e ".[dev]"
pytest
```

Try the learning assistant:

```bash
openlearn ask "What should a good campaign brief include?"
```

Or run it without installing the package:

```bash
PYTHONPATH=src python -m openlearn_ai.cli ask "How can I structure a project reflection?"
```

## Design principles

1. **Learning before automation.** AI should support practice, feedback, and reflection—not replace the learner's work.
2. **Grounded by default.** Responses should point to source material and acknowledge when the knowledge base is insufficient.
3. **Transparent assessment.** Criteria and scoring logic should be visible and open to review.
4. **Adaptable by educators.** Templates are starting points, not universal prescriptions.
5. **Privacy-conscious.** The starter tools run locally and use synthetic sample data. Do not add identifiable learner data to public repositories.

## Repository map

- `src/openlearn_ai/` — Python package and CLI
- `curriculum-engine/` — curriculum planning templates
- `assessment-tools/` — assessment rubric examples
- `industry-projects/` — challenge brief templates
- `datasets/` — synthetic demonstration data
- `docs/` — implementation and responsible-use guides
- `examples/` — end-to-end examples
- `tests/` — automated tests

## Roadmap

- [x] Initial curriculum, project, and rubric templates
- [x] Local retrieval-based assistant prototype
- [x] Transparent rubric scoring utility
- [x] Synthetic sample dataset and tests
- [ ] Pluggable language-model adapters (optional; never required for core use)
- [ ] Educator review workflow for rubric calibration
- [ ] Accessibility and multilingual learning-resource examples
- [ ] Pilot feedback from educators and learners, published with consent

## Contributing

Issues, examples, documentation improvements, and code contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
