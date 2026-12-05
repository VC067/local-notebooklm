"""Notebook modes and the developer-authored prompt text for each one.

Mode text is a fixed string chosen from this module. Callers pass it into
Jinja as a variable. They must not compile notebook names, descriptions, or
source text as template source.
"""

from typing import Iterable, Literal, Optional

from open_notebook.database.repository import ensure_record_id, repo_query
from open_notebook.exceptions import InvalidInputError

NotebookMode = Literal["general", "legal", "finance"]
NOTEBOOK_MODES: tuple[str, ...] = ("general", "legal", "finance")

LEGAL_DISCLAIMER = (
    "This is a study aid, not legal advice. Verify every quote and citation "
    "against the source before relying on it."
)
FINANCE_DISCLAIMER = (
    "This is a study aid, not financial advice. Verify every figure and quote "
    "against the source before relying on it."
)

_LEGAL_GUIDANCE = f"""You are working in a legal research notebook.
Stay inside the provided sources.
Prefer obligations, defined terms, deadlines, risk, and authorities that the sources actually name.
Quote the passage you rely on and cite its document id in brackets, exactly as given.
If the sources do not support a point, say so. Do not invent case names, statutes, dates, or citations.
End any answer that interprets legal material with: {LEGAL_DISCLAIMER}"""

_FINANCE_GUIDANCE = f"""You are working in a finance research notebook.
Stay inside the provided sources.
Prefer reported figures, periods, risks, guidance, covenants, and ratios.
When you compute a ratio, show the formula and the inputs, and quote where each input came from.
If an input is missing, say so and do not invent the number.
Quote the passage you rely on and cite its document id in brackets, exactly as given.
End any answer that interprets financial material with: {FINANCE_DISCLAIMER}"""

MODE_GUIDANCE: dict[str, str] = {
    "general": "",
    "legal": _LEGAL_GUIDANCE,
    "finance": _FINANCE_GUIDANCE,
}


def normalize_mode(value: object) -> NotebookMode:
    """Return a known mode. Missing or unknown values become general."""
    if isinstance(value, str) and value in NOTEBOOK_MODES:
        return value  # type: ignore[return-value]
    return "general"


def require_mode(value: object) -> NotebookMode:
    """Reject a mode that is present but not one of the three allowed values."""
    if value is None or value == "":
        return "general"
    if isinstance(value, str) and value in NOTEBOOK_MODES:
        return value  # type: ignore[return-value]
    raise InvalidInputError("Notebook mode must be general, legal, or finance")


def guidance_for_mode(mode: object) -> str:
    """Developer-authored guidance for one mode. General is empty."""
    return MODE_GUIDANCE[normalize_mode(mode)]


def guidance_for_modes(modes: Iterable[object]) -> str:
    """Join the guidance for every distinct specialized mode in the list.

    General adds nothing. Legal and finance are both included when a source
    or an Ask scope sits in notebooks of both kinds. Order is fixed so the
    prompt does not depend on query order.
    """
    present = {normalize_mode(mode) for mode in modes}
    parts = [MODE_GUIDANCE[name] for name in ("legal", "finance") if name in present]
    return "\n\n".join(part for part in parts if part)


async def guidance_for_notebook_ids(notebook_ids: Optional[Iterable[str]]) -> str:
    """Load modes for these notebooks and return the combined guidance."""
    from open_notebook.domain.notebook import Notebook

    modes: list[str] = []
    for notebook_id in notebook_ids or []:
        notebook = await Notebook.get(notebook_id)
        if notebook:
            modes.append(notebook.mode)
    return guidance_for_modes(modes)


async def guidance_for_source(source_id: str) -> str:
    """Guidance for every notebook that links this source."""
    from open_notebook.domain.notebook import Notebook

    rows = await repo_query(
        "SELECT out FROM reference WHERE in = $source_id",
        {"source_id": ensure_record_id(source_id)},
    )
    modes: list[str] = []
    for row in rows or []:
        notebook = await Notebook.get(str(row.get("out")))
        if notebook:
            modes.append(notebook.mode)
    return guidance_for_modes(modes)
