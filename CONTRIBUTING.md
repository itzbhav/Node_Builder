# Contributing to Universal Integration Builder

Thank you for your interest in contributing to Universal Integration Builder! This document provides guidelines and information for contributors.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 14+
- Git
- OpenAI API key (optional, for enhanced features)

### Development Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/yourusername/universal-integration-builder.git
   cd universal-integration-builder
   ```

2. **Backend Setup**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   ```

4. **Environment Variables**
   ```bash
   # backend/.env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 🧪 Testing

### Run All Tests
```bash
python test_complete_system.py
```

### Test Specific Components
```bash
# Test LLM prompts
python test_llm_prompt_fix.py

# Test comprehensive diagnosis
python test_comprehensive_diagnosis.py

# Test final system
python test_final_system.py
```

### Test URLs
- **Notion API**: `https://developers.notion.com/reference`
- **Jira API**: `https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/`
- **GitHub REST**: `https://docs.github.com/en/rest`
- **Slack API**: `https://api.slack.com/methods`

## 📝 Development Guidelines

### Code Style

**Python (Backend)**
- Follow PEP 8 style guide
- Use type hints where possible
- Add docstrings to functions and classes
- Keep functions under 50 lines

**JavaScript (Frontend)**
- Use ES6+ features
- Follow React best practices
- Use meaningful variable names
- Add JSDoc comments for complex functions

### Commit Messages
Use conventional commit format:
```
type(scope): description

feat(extraction): add enhanced pattern matching for Notion API
fix(frontend): resolve React key duplication issue
docs(readme): update installation instructions
test(llm): add comprehensive diagnosis tests
```

### Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write code following style guidelines
   - Add tests for new functionality
   - Update documentation if needed

3. **Test your changes**
   ```bash
   python test_complete_system.py
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "feat(scope): description of changes"
   ```

5. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

## 🎯 Areas for Contribution

### High Priority
- **Enhanced Extraction**: Improve pattern matching for specific platforms
- **OpenAI Integration**: Better LLM prompts and analysis
- **Error Handling**: Comprehensive error handling and recovery
- **Performance**: Optimize processing speed and memory usage

### Medium Priority
- **New Platforms**: Add support for additional APIs
- **UI Improvements**: Better user experience and interface
- **Documentation**: Improve guides and examples
- **Testing**: Add more comprehensive test coverage

### Low Priority
- **Internationalization**: Multi-language support
- **Advanced Features**: Real-time collaboration, custom templates
- **Enterprise Features**: SSO, advanced security, monitoring

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Environment Information**
   - OS and version
   - Python version
   - Node.js version
   - Browser (if frontend issue)

2. **Steps to Reproduce**
   - Clear, step-by-step instructions
   - Test URL or platform used
   - Expected vs actual behavior

3. **Error Messages**
   - Full error traceback
   - Console logs
   - Network tab information

4. **Additional Context**
   - Screenshots if applicable
   - Sample data or URLs
   - Any workarounds found

## 💡 Feature Requests

When suggesting features:

1. **Describe the Problem**
   - What issue does this solve?
   - Who would benefit from this feature?

2. **Propose a Solution**
   - How should this feature work?
   - What would the user experience be?

3. **Consider Implementation**
   - Is this technically feasible?
   - What resources would be needed?

## 📚 Documentation

### Adding Documentation
- Update README.md for user-facing changes
- Add inline comments for complex code
- Create example files for new features
- Update API documentation if endpoints change

### Documentation Standards
- Use clear, concise language
- Include code examples
- Add screenshots for UI changes
- Keep documentation up to date

## 🔧 Development Tools

### Recommended Tools
- **IDE**: VS Code with Python and JavaScript extensions
- **Linting**: flake8 for Python, ESLint for JavaScript
- **Formatting**: black for Python, Prettier for JavaScript
- **Testing**: pytest for Python, Jest for JavaScript

### VS Code Extensions
- Python
- Pylance
- ESLint
- Prettier
- GitLens
- REST Client

## 🎉 Recognition

Contributors will be recognized in:
- README.md contributors section
- GitHub contributors page
- Release notes
- Project documentation

## 📞 Getting Help

- **Issues**: [GitHub Issues](https://github.com/yourusername/universal-integration-builder/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/universal-integration-builder/discussions)
- **Email**: support@universalintegrationbuilder.com

## 🙏 Thank You

Thank you for contributing to Universal Integration Builder! Your contributions help make API integration easier for developers worldwide.

---

**Happy coding! 🚀** 