"""Markdown output formatter."""
from typing import Dict, List
from datetime import datetime


class MarkdownFormatter:
    """Format changelog as Markdown."""

    TYPE_HEADERS = {
        'feat': 'Features',
        'fix': 'Bug Fixes',
        'perf': 'Performance',
        'refactor': 'Refactoring',
        'docs': 'Documentation',
        'test': 'Tests',
        'chore': 'Chores',
        'breaking': 'Breaking Changes',
        'other': 'Other Changes'
    }

    def format_all(self, commits: Dict[str, List[Dict]]) -> str:
        """Format all commits into changelog."""
        lines = ["# Changelog\n"]
        lines.append("All notable changes to this project will be documented in this file.\n")

        # Add breaking changes first
        if commits.get('breaking'):
            lines.append("## Breaking Changes\n")
            for commit in commits['breaking']:
                lines.append(self._format_commit(commit))
            lines.append("")

        # Add other sections
        for commit_type in ['feat', 'fix', 'perf', 'refactor', 'docs', 'test', 'chore', 'other']:
            if commits.get(commit_type):
                header = self.TYPE_HEADERS.get(commit_type, commit_type.title())
                lines.append(f"## {header}\n")
                for commit in commits[commit_type]:
                    lines.append(self._format_commit(commit))
                lines.append("")

        return "\n".join(lines)

    def format_version(self, version: str, commits: Dict[str, List[Dict]], date: str = None) -> str:
        """Format a specific version."""
        if not date:
            date = datetime.now().strftime('%Y-%m-%d')

        lines = [f"## [{version}]({date})\n"]

        # Breaking changes
        if commits.get('breaking'):
            lines.append("### Breaking Changes\n")
            for commit in commits['breaking']:
                lines.append(self._format_commit(commit))
            lines.append("")

        # Features
        if commits.get('feat'):
            lines.append("### Features\n")
            for commit in commits['feat']:
                lines.append(self._format_commit(commit))
            lines.append("")

        # Fixes
        if commits.get('fix'):
            lines.append("### Bug Fixes\n")
            for commit in commits['fix']:
                lines.append(self._format_commit(commit))
            lines.append("")

        # Performance
        if commits.get('perf'):
            lines.append("### Performance\n")
            for commit in commits['perf']:
                lines.append(self._format_commit(commit))
            lines.append("")

        return "\n".join(lines)

    def _format_commit(self, commit: Dict) -> str:
        """Format a single commit."""
        message = commit.get('message', '')
        scope = commit.get('scope')
        hash_val = commit.get('hash', '')
        pr = commit.get('pr')

        if scope:
            message = f"**{scope}:** {message}"

        if pr:
            message = f"{message} (#{pr})"
        elif hash_val:
            message = f"{message} ({hash_val})"

        return f"- {message}\n"
