"""Conventional commit parser."""
import re
from typing import Dict, Optional


class ConventionalCommitParser:
    """Parse conventional commit messages."""

    # Conventional commits pattern
    # type(scope): description
    # or
    # type: description
    PATTERN = re.compile(
        r'^(?P<type>\w+)'  # type
        r'(?:\((?P<scope>[^)]+)\))?'  # optional scope
        r'(?P<breaking>!)?'  # optional breaking change indicator
        r':\s+(?P<subject>.+)'  # subject
    )

    # Breaking change footer
    BREAKING_PATTERN = re.compile(
        r'(?:BREAKING[- ]CHANGE|BREAKING CHANGE):\s*(.+)',
        re.IGNORECASE
    )

    VALID_TYPES = [
        'feat', 'fix', 'docs', 'style', 'refactor', 'perf',
        'test', 'build', 'ci', 'chore', 'revert'
    ]

    def parse(self, message: str) -> Dict:
        """Parse a commit message.
        
        Args:
            message: Commit message
            
        Returns:
            Parsed commit dictionary
        """
        result = {
            'type': 'other',
            'scope': None,
            'subject': message,
            'breaking': False,
            'body': None,
            'footer': None
        }

        # Split message into header and body
        lines = message.split('\n')
        header = lines[0]
        body = '\n'.join(lines[1:]) if len(lines) > 1 else None

        # Parse header
        match = self.PATTERN.match(header)
        if match:
            result['type'] = match.group('type').lower()
            result['scope'] = match.group('scope')
            result['subject'] = match.group('subject')

            if match.group('breaking'):
                result['breaking'] = True

            if result['type'] not in self.VALID_TYPES:
                result['type'] = 'other'

        # Check for breaking changes in body
        if body:
            breaking_match = self.BREAKING_PATTERN.search(body)
            if breaking_match:
                result['breaking'] = True
                result['body'] = body
            else:
                result['body'] = body

        return result

    def is_breaking(self, message: str) -> bool:
        """Check if a commit is a breaking change."""
        parsed = self.parse(message)
        return parsed.get('breaking', False)

    def get_type(self, message: str) -> str:
        """Get the type of a commit."""
        parsed = self.parse(message)
        return parsed.get('type', 'other')
