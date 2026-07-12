#!/usr/bin/env python3
"""Command-line interface for changelog-maker."""
import argparse
import sys
from src.maker.engine import ChangelogMaker


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        prog='changelog',
        description='Generate changelog from git history'
    )

    parser.add_argument(
        '--version',
        help='Version for changelog header'
    )
    parser.add_argument(
        '--from',
        dest='from_ref',
        help='Start git ref'
    )
    parser.add_argument(
        '--to',
        dest='to_ref',
        help='End git ref'
    )
    parser.add_argument(
        '--since',
        help='Start date (YYYY-MM-DD)'
    )
    parser.add_argument(
        '--until',
        help='End date (YYYY-MM-DD)'
    )
    parser.add_argument(
        '-f', '--format',
        choices=['markdown', 'html', 'json'],
        default='markdown',
        help='Output format'
    )
    parser.add_argument(
        '-o', '--output',
        help='Output file path'
    )
    parser.add_argument(
        '--latest-tag',
        action='store_true',
        help='Generate from latest tag'
    )
    parser.add_argument(
        '--list-tags',
        action='store_true',
        help='List all tags'
    )
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Verbose output'
    )

    args = parser.parse_args()

    maker = ChangelogMaker()

    if args.list_tags:
        tags = maker.get_tags()
        print("Available tags:")
        for tag in tags:
            print(f"  {tag}")
        return 0

    if args.latest_tag:
        latest = maker.get_latest_tag()
        if latest:
            args.from_ref = latest

    changelog = maker.generate(
        from_ref=args.from_ref,
        to_ref=args.to_ref,
        since=args.since,
        until=args.until,
        version=args.version
    )

    if args.output:
        with open(args.output, 'w') as f:
            f.write(changelog)
        print(f"Changelog written to {args.output}")
    else:
        print(changelog)

    return 0


if __name__ == '__main__':
    sys.exit(main())
