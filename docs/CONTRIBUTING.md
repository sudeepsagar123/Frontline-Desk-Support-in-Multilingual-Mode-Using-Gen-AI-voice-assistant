# Contributing Guidelines

## Code of Conduct

- Be respectful and inclusive
- Follow best practices
- Write clean, maintainable code
- Document your changes

## Getting Started

### 1. Fork & Clone

```bash
git clone https://github.com/your-repo/frontline-voice-assistant.git
cd frontline-voice-assistant
```

### 2. Create Branch

```bash
git checkout -b feature/your-feature
git checkout -b fix/your-bugfix
```

### 3. Make Changes

- Follow code style guidelines
- Write tests for new features
- Update documentation

### 4. Commit

```bash
git commit -m "feat: Add new feature"
git commit -m "fix: Resolve issue"
```

### 5. Push & Create PR

```bash
git push origin feature/your-feature
```

## Code Style

### Python

```python
# Use PEP 8 style guide
# Line length: 88 characters (Black formatter)
# Type hints required
# Docstrings required for all functions

def process_text(text: str, language: str = "en") -> dict:
    """
    Process text and return results.
    
    Args:
        text: Input text
        language: Language code
    
    Returns:
        Processing results
    """
    pass
```

### TypeScript/React

```typescript
// Use 2-space indentation
// Semicolons required
// Props should be typed
// Export components at bottom

interface MessageProps {
  id: string;
  content: string;
  timestamp: string;
}

export const Message: React.FC<MessageProps> = ({ id, content, timestamp }) => {
  return <div>{content}</div>;
};
```

## Testing

### Backend Tests

```bash
cd backend
pytest tests/
pytest tests/test_nlp_service.py
pytest tests/test_speech_service.py -v
```

### Frontend Tests

```bash
cd frontend
npm test
npm run test:e2e
```

## Documentation

### Code Comments

```python
# Bad
x = y + 1  # increment y

# Good
counter = user_input_count + 1  # track total messages
```

### Docstrings

```python
def detect_intent(text: str, language: str) -> dict:
    """
    Detect user intent from input text.
    
    This function analyzes the user input and returns the detected
    primary intent along with alternative intents and confidence scores.
    
    Args:
        text: The user input text to analyze
        language: Language code (e.g., 'en', 'es', 'fr')
    
    Returns:
        Dictionary containing:
            - primary_intent: Main detected intent with confidence
            - alternatives: List of alternative intents
            - confidence_score: Overall confidence (0-1)
    
    Raises:
        ValueError: If text is empty or too long
        LanguageNotSupportedError: If language is not supported
    
    Example:
        >>> result = detect_intent("Where is my order?", "en")
        >>> result['primary_intent']['name']
        'tracking'
    """
    pass
```

## Pull Request Process

1. **Describe Changes**
   - Clear PR title
   - Detailed description
   - Related issues (#123)

2. **Quality Checklist**
   - [ ] Code follows style guide
   - [ ] Tests written and passing
   - [ ] Documentation updated
   - [ ] No breaking changes
   - [ ] Changelog updated

3. **Review Process**
   - At least 2 approvals required
   - All checks must pass
   - Address feedback

## Release Process

### Version Numbering (Semantic Versioning)

- MAJOR: Breaking changes
- MINOR: New features (backward compatible)
- PATCH: Bug fixes

### Releasing

```bash
# Update version in package.json and setup.py
npm version patch  # or minor/major

# Tag release
git tag v1.2.3
git push origin v1.2.3

# Build and publish
docker build -t frontline-voice-assistant:v1.2.3 .
docker push your-registry/frontline-voice-assistant:v1.2.3
```

## Issue Reporting

### Bug Report Template

```markdown
**Description**
Clear description of the bug

**Steps to Reproduce**
1. ...
2. ...

**Expected Behavior**
What should happen

**Actual Behavior**
What actually happens

**Environment**
- OS: ...
- Browser: ...
- Version: ...

**Screenshots**
[If applicable]

**Error Logs**
```
[Error output here]
```
```

### Feature Request Template

```markdown
**Description**
Description of the feature

**Use Case**
Why is this needed?

**Proposed Solution**
How should this work?

**Alternatives**
Other approaches considered

**Additional Context**
Any other information
```

## Development Tips

### Local Development

```bash
# Install development dependencies
pip install -r backend/requirements-dev.txt
npm install --save-dev (frontend)

# Enable pre-commit hooks
pre-commit install

# Format code
black backend/
prettier --write frontend/

# Lint code
pylint backend/
eslint frontend/

# Type check
mypy backend/
tsc frontend/
```

### Debugging

```python
# Backend debugging
import pdb; pdb.set_trace()

# Or use VS Code debugger
```

```typescript
// Frontend debugging
console.log('Debug:', variable);
debugger;
```

## Performance Considerations

- Minimize database queries
- Use caching effectively
- Optimize images/assets
- Async operations for I/O
- Connection pooling

## Security

- Never commit secrets
- Use environment variables
- Validate all inputs
- Sanitize outputs
- Use parameterized queries
- Keep dependencies updated

## Resources

- [Python Style Guide](https://pep8.org)
- [TypeScript Best Practices](https://www.typescriptlang.org/docs)
- [React Guidelines](https://react.dev)
- [Git Workflow](https://git-scm.com/book)

---

**Thank you for contributing! 🙏**
