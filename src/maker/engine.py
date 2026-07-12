"""Main changelog generation engine."""
import subprocess
import re
from typing import List, Dict, Optional
from datetime import datetime
from ..parsers.conventional import ConventionalCommitParser
from ..formatters.markdown import MarkdownFormatter


class ChangelogMaker:
    """Generate changelogs from git history."""

    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.parser = ConventionalCommitParser()
        self.formatter = MarkdownFormatter()

    def generate(
        self,
        from_ref: str = None,
        to_ref: str = None,
        since: str = None,
        until: str = None,
        version: str = None
    ) -> str:
        """Generate changelog.
        
        Args:
            from_ref: Start git ref (tag, branch, commit)
            to_ref: End git ref
            since: Start date
            until: End date
            version: Version for changelog header
            
        Returns:
            Generated changelog string
        """
        commits = self._get_commits(from_ref, to_ref, since, until)
        parsed_commits = self._parse_commits(commits)

        if version:
            return self.formatter.format_version(version, parsed_commits, datetime.now().isoformat())

        return self.formatter.format_all(parsed_commits)

    def _get_commits(
        self,
        from_ref: str = None,
        to_ref: str = None,
        since: str = None,
        until: str = None
    ) -> List[str]:
        """Get git commits."""
        cmd = ["git", "log", "--pretty=format:%H|||%s|||%an|||%ai"]

        if from_ref:
            if to_ref:
                cmd.append(f"{from_ref}..{to_ref}")
            else:
                cmd.append(f"{from_ref}..HEAD")
        elif to_ref:
            cmd.append(to_ref)

        if since:
            cmd.extend(["--since", since])
        if until:
            cmd.extend(["--until", until])

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=".")
            return result.stdout.strip().split('\n') if result.stdout.strip() else []
        except Exception:
            return []

    def _parse_commits(self, commits: List[str]) -> Dict[str, List[Dict]]:
        """Parse commits into categories."""
        categorized = {
            'feat': [],
            'fix': [],
            'perf': [],
            'refactor': [],
            'docs': [],
            'test': [],
            'chore': [],
            'breaking': [],
            'other': []
        }

        for commit_line in commits:
            if not commit_line:
                continue

            parts = commit_line.split('|||')
            if len(parts) < 4:
                continue

            commit_hash, message, author, date = parts

            parsed = self.parser.parse(message)
            commit_type = parsed.get('type', 'other')
            is_breaking = parsed.get('breaking', False)

            commit_info = {
                'hash': commit_hash[:8],
                'message': parsed.get('subject', message),
                'author': author,
                'date': date,
                'scope': parsed.get('scope'),
                'breaking': is_breaking
            }

            if is_breaking:
                categorized['breaking'].append(commit_info)

            if commit_type in categorized:
                categorized[commit_type].append(commit_info)
            else:
                categorized['other'].append(commit_info)

        return categorized

    def get_latest_tag(self) -> Optional[str]:
        """Get the latest git tag."""
        try:
            result = subprocess.run(
                ["git", "describe", "--tags", "--abbrev=0"],
                capture_output=True,
                text=True
            )
            return result.stdout.strip() if result.returncode == 0 else None
        except Exception:
            return None

    def get_tags(self) -> List[str]:
        """Get all git tags."""
        try:
            result = subprocess.run(
                ["git", "tag", "--sort=-v:refname"],
                capture_output=True,
                text=True
            )
            return result.stdout.strip().split('\n') if result.stdout.strip() else []
        except Exception:
            return []
