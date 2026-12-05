"""Plain-text payload for comparing two sources.

The texts are data. The caller renders a fixed template, or passes this
string as the human message of a transformation. Neither path compiles the
source text as Jinja source.
"""

from typing import Optional


def build_compare_text(
    a_id: str,
    a_title: Optional[str],
    a_text: str,
    b_id: str,
    b_title: Optional[str],
    b_text: str,
) -> str:
    """Lay two sources out so a model can summarize what changed."""
    return (
        "SOURCE A\n"
        f"id: {a_id}\n"
        f"title: {a_title or 'Untitled'}\n"
        "text:\n"
        f"{a_text}\n\n"
        "SOURCE B\n"
        f"id: {b_id}\n"
        f"title: {b_title or 'Untitled'}\n"
        "text:\n"
        f"{b_text}\n"
    )
