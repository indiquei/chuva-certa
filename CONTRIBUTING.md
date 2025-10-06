# Contributing to ChuvaCerta

Thank you for your interest in contributing to ChuvaCerta! This document provides guidelines for contributing to the project.

## 🎯 Ways to Contribute

- **Bug Reports**: Found a bug? Open an issue with details
- **Feature Requests**: Have an idea? Suggest new features
- **Code Contributions**: Submit pull requests
- **Documentation**: Improve docs, add examples
- **Testing**: Write tests, report test results
- **Translations**: Help translate the interface

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- Git
- NASA Earthdata account ([register here](https://urs.earthdata.nasa.gov/users/new))
- Docker (optional but recommended)

### Setup Development Environment

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/YOUR-USERNAME/chuva-certa.git
   cd chuva-certa
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your NASA Earthdata credentials
   ```

5. **Run tests**
   ```bash
   pytest
   ```

## 📝 Development Workflow

### Branch Naming

- `feature/feature-name` - New features
- `fix/bug-description` - Bug fixes
- `docs/update-description` - Documentation updates
- `refactor/component-name` - Code refactoring
- `test/test-description` - Test additions

### Commit Messages

Follow the conventional commits format:

```
type(scope): brief description

Detailed description if needed

Fixes #issue-number
```

**Types**: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

**Examples**:
```
feat(api): add endpoint for location-specific nowcast
fix(model): correct bias calculation in MERRA-2 processing
docs(readme): update installation instructions
```

### Code Style

- **Python**: Follow PEP 8
- **Formatting**: Use `black` for code formatting
- **Linting**: Use `flake8` for linting
- **Type Hints**: Add type hints to function signatures

Run before committing:
```bash
# Format code
black src/ api/ tests/

# Check linting
flake8 src/ api/ tests/

# Type checking
mypy src/ api/
```

### Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for >80% code coverage

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov=api --cov-report=html

# Run specific test file
pytest tests/test_gpm_fetcher.py
```

## 🔀 Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write code
   - Add tests
   - Update documentation

3. **Commit your changes**
   ```bash
   git add .
   git commit -m "feat: your feature description"
   ```

4. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Open a Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Select your fork and branch
   - Fill in PR template with:
     - Description of changes
     - Related issue numbers
     - Testing performed
     - Screenshots (if UI changes)

6. **Address review feedback**
   - Make requested changes
   - Push updates to the same branch
   - Respond to review comments

## 🐛 Reporting Bugs

When reporting bugs, please include:

- **Description**: Clear description of the bug
- **Steps to Reproduce**: Detailed steps
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happens
- **Environment**:
  - OS and version
  - Python version
  - Browser (for frontend issues)
- **Logs**: Relevant error messages or logs
- **Screenshots**: If applicable

## 💡 Suggesting Features

For feature requests, please include:

- **Use Case**: Why is this feature needed?
- **Proposed Solution**: How should it work?
- **Alternatives**: Other approaches considered
- **Additional Context**: Any other relevant information

## 📚 Documentation

- Update README.md for user-facing changes
- Add docstrings to all functions and classes
- Update API documentation for endpoint changes
- Add examples for new features

## 🧪 Testing Guidelines

### Unit Tests

- Test individual functions and classes
- Mock external dependencies (NASA APIs, etc.)
- Use fixtures for test data

### Integration Tests

- Test end-to-end workflows
- Use sample/historical data
- Validate API responses

### Test Structure

```python
def test_function_name():
    """
    Test description.

    Validates that function_name correctly handles expected inputs.
    """
    # Arrange
    input_data = ...

    # Act
    result = function_name(input_data)

    # Assert
    assert result == expected_output
```

## 🤝 Code of Conduct

### Our Standards

- Be respectful and inclusive
- Welcome diverse perspectives
- Focus on constructive feedback
- Prioritize community wellbeing

### Unacceptable Behavior

- Harassment or discrimination
- Trolling or insulting comments
- Personal or political attacks
- Publishing others' private information

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🙋 Questions?

- Open an issue with the `question` label
- Reach out to maintainers
- Check existing documentation and issues

## 🌟 Recognition

Contributors will be recognized in:

- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to ChuvaCerta! 🌧️✨
