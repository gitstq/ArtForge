# 🤝 Contributing to ArtForge

Thank you for your interest in contributing to ArtForge! This document provides guidelines for contributing.

## 📋 How to Contribute

### 1. Fork & Clone
```bash
git clone https://github.com/your-username/ArtForge.git
cd ArtForge
pip install -e .
```

### 2. Create a Branch
```bash
git checkout -b feature/your-feature-name
```

### 3. Make Changes & Test
```bash
PYTHONPATH=src python -m pytest tests/ -v
```

### 4. Commit (Conventional Commits)
```
feat: add new font style
fix: correct character rendering in slant font
docs: update README examples
test: add tests for image converter
refactor: optimize color rendering performance
```

### 5. Push & Create PR
```bash
git push origin feature/your-feature-name
```

## 📝 Code Style

- Python 3.8+ compatible
- Follow PEP 8
- Add docstrings to all public methods
- Maintain zero external dependency principle

## 🐛 Reporting Issues

When reporting bugs, please include:
- Python version
- Operating system
- Command that caused the error
- Full error traceback

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.
