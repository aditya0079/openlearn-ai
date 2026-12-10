"""Command-line interface for the local learning assistant."""
from __future__ import annotations

import argparse
from pathlib import Path

from .assistant import Passage, answer_from_sources, load_markdown_folder


def main() -> None:
    parser = argparse.ArgumentParser(prog="openlearn")
    subparsers = parser.add_subparsers(dest="command", required=True)
    ask = subparsers.add_parser("ask", help="retrieve relevant local learning resources")
    ask.add_argument("question", help="question to search for")
    ask.add_argument(
        "--knowledge",
        default="examples/knowledge",
        help="folder containing Markdown knowledge files",
    )
    args = parser.parse_args()

    if args.command == "ask":
        passages = load_markdown_folder(Path(args.knowledge))
        if not passages:
            passages = [
                Passage(
                    source="built-in-guidance",
                    text=(
                        "A useful project reflection describes the goal, the work "
                        "attempted, evidence collected, decisions made, what changed, "
                        "and one concrete next step."
                    ),
                )
            ]
        print(answer_from_sources(args.question, passages))


if __name__ == "__main__":
    main()
