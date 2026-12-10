# Contributing to OpenLearn AI

Thanks for considering a contribution. The project is at an early stage, so clear examples and thoughtful documentation are especially valuable.

## Ways to contribute

- Improve a curriculum or challenge template.
- Add a small, well-tested utility.
- Provide an example lesson using synthetic data.
- Improve accessibility, clarity, or responsible-use guidance.
- Report a bug or propose a focused feature.

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Pull request checklist

- [ ] The change has a clear learning-design or developer use case.
- [ ] Tests cover new behaviour where appropriate.
- [ ] Documentation explains assumptions and limitations.
- [ ] Sample data is synthetic and contains no personal information.
- [ ] Automated scoring or AI suggestions are not described as definitive judgments.
- [ ] The change does not add secrets, credentials, or copyrighted material without permission.

Please keep pull requests focused. For substantial changes, open an issue first to discuss the problem and proposed approach.
