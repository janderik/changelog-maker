# changelog-maker

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Build Status](https://img.shields.io/badge/build-passing-brightgreen)]()
[![PyPI Version](https://img.shields.io/badge/PyPI-v1.0.0-orange)]()
[![Downloads](https://img.shields.io/badge/downloads-10K+-blue)]()

An automated changelog generator from git history supporting conventional commits, multiple output formats, and CI/CD integration.

## Features

- Conventional commits support
- Multiple output formats (Markdown, HTML, JSON)
- Git history parsing
- Version tagging support
- Breaking changes detection
- CI/CD integration
- Custom changelog templates
- Monorepo support
- PR/issue linking

## Commit Conventions

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

| Type | Description |
|------|-------------|
| feat | New feature |
| fix | Bug fix |
| docs | Documentation |
| style | Formatting |
| refactor | Code refactoring |
| perf | Performance |
| test | Tests |
| build | Build system |
| ci | CI/CD |
| chore | Maintenance |
| revert | Revert |

## Architecture

```
changelog-maker/
├── src/
│   ├── maker/            # Core generation engine
│   │   ├── __init__.py
│   │   ├── engine.py     # Main generator
│   │   └── git_parser.py # Git history parser
│   ├── parsers/          # Commit parsers
│   │   ├── __init__.py
│   │   ├── conventional.py
│   │   └── custom.py
│   └── formatters/       # Output formatters
│       ├── __init__.py
│       ├── markdown.py
│       ├── html.py
│       └── json_formatter.py
├── cli.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Installation

### From PyPI

```bash
pip install changelog-maker
```

### From Source

```bash
git clone https://github.com/janderik/changelog-maker.git
cd changelog-maker
pip install -e .
```

## Usage

### Basic Usage

```bash
# Generate changelog from git history
changelog

# Generate changelog for specific version
changelog --version 1.2.0

# Generate changelog for date range
changelog --since 2024-01-01 --until 2024-12-31
```

### Output Formats

```bash
# Markdown (default)
changelog --format markdown

# HTML
changelog --format html

# JSON
changelog --format json

# Output to file
changelog --output CHANGELOG.md
```

### Configuration

Create `.changelog.yaml`:

```yaml
# Commit types to include
types:
  - feat
  - fix
  - perf
  - refactor

# Exclude patterns
exclude:
  - "^docs:"
  - "^test:"

# Template
template: |
  # Changelog
  
  {{#versions}}
  ## {{version}} ({{date}})
  
  {{#sections}}
  ### {{type}}
  {{#commits}}
  - {{message}} ({{hash}})
  {{/commits}}
  {{/sections}}
  {{/versions}}
```

### Version Tagging

```bash
# Generate changelog up to latest tag
changelog --latest-tag

# Generate changelog between tags
changelog --from v1.0.0 --to v2.0.0

# Create new version
changelog --version 2.0.0 --bump major
```

### CI/CD Integration

```yaml
# GitHub Actions
- name: Generate changelog
  uses: janderik/changelog-maker-action@v1
  with:
    output: CHANGELOG.md
    version: ${{ github.event.release.tag_name }}

# GitLab CI
changelog:
  script:
    - changelog --version $CI_COMMIT_TAG --output CHANGELOG.md
```

## Output Example

```markdown
# Changelog

## [2.0.0](v2.0.0) - 2024-01-15

### Features
- Add user authentication (#123)
- Implement dark mode (#124)

### Bug Fixes
- Fix login timeout issue (#120)
- Resolve memory leak (#121)

### Breaking Changes
- Remove deprecated API endpoints (#119)

## [1.0.0](v1.0.0) - 2024-01-01

### Features
- Initial release
```

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
