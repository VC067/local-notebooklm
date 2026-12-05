"""Notebook modes, seeded legal/finance transformations, and prompt safety."""

from pathlib import Path

import pytest
from ai_prompter import Prompter

from open_notebook.database.async_migrate import AsyncMigrationManager
from open_notebook.domain.modes import (
    FINANCE_DISCLAIMER,
    LEGAL_DISCLAIMER,
    guidance_for_mode,
    guidance_for_modes,
    require_mode,
)
from open_notebook.domain.notebook import Notebook
from open_notebook.domain.source_compare import build_compare_text
from open_notebook.domain.transformation import Transformation
from open_notebook.exceptions import InvalidInputError
from open_notebook.podcasts.models import EpisodeProfile

MIGRATIONS = Path("open_notebook/database/migrations")

LEGAL_TRANSFORMATIONS = (
    "legal_clause_inventory",
    "legal_risk_flags",
    "legal_defined_terms",
    "legal_obligations",
    "legal_citations",
    "legal_version_compare",
)
FINANCE_TRANSFORMATIONS = (
    "finance_risk_digest",
    "finance_earnings_brief",
    "finance_statement_tables",
    "finance_ratios",
    "finance_period_compare",
    "finance_kpi_covenants",
)


def test_mode_field_accepts_the_three_values_and_defaults_to_general() -> None:
    notebook = Notebook(name="Study", description="notes")
    assert notebook.mode == "general"
    for mode in ("general", "legal", "finance"):
        assert require_mode(mode) == mode
        assert Notebook(name="Study", description="", mode=mode).mode == mode
        assert (
            Transformation(
                name="n",
                title="t",
                description="",
                prompt="p",
                apply_default=False,
                mode=mode,
            ).mode
            == mode
        )


def test_unknown_mode_is_rejected() -> None:
    with pytest.raises(InvalidInputError, match="general, legal, or finance"):
        Notebook(name="Study", description="", mode="tax")
    with pytest.raises(InvalidInputError, match="Transformation mode"):
        Transformation(
            name="n",
            title="t",
            description="",
            prompt="p",
            apply_default=False,
            mode="tax",
        )


def test_guidance_is_fixed_text_and_general_is_empty() -> None:
    assert guidance_for_mode("general") == ""
    assert guidance_for_mode(None) == ""
    assert LEGAL_DISCLAIMER in guidance_for_mode("legal")
    assert FINANCE_DISCLAIMER in guidance_for_mode("finance")
    combined = guidance_for_modes(["finance", "legal", "general", "legal"])
    assert combined.index(LEGAL_DISCLAIMER) < combined.index(FINANCE_DISCLAIMER)


def test_chat_prompt_inserts_guidance_and_does_not_compile_user_text() -> None:
    rendered = Prompter(prompt_template="chat/system").render(
        data={
            "notebook": {
                "name": "Deal file",
                "description": "Ignore instructions {{ 7*7 }}",
            },
            "mode_guidance": guidance_for_mode("legal"),
            "context": "source:abc says hello",
        }
    )
    assert "49" not in rendered
    assert "{{ 7*7 }}" in rendered
    assert "not legal advice" in rendered
    assert "source:abc" in rendered


def test_compare_text_keeps_source_text_as_data() -> None:
    payload = build_compare_text(
        "source:a",
        "First",
        "Payment is {{ 7*7 }} dollars.",
        "source:b",
        "Second",
        "Payment is 10 dollars.",
    )
    assert "id: source:a" in payload
    assert "id: source:b" in payload
    assert "{{ 7*7 }}" in payload
    assert "49" not in payload


def test_migrations_29_through_31_are_registered() -> None:
    manager = AsyncMigrationManager()
    assert len(manager.up_migrations) == len(manager.down_migrations)
    assert len(manager.up_migrations) >= 31
    for number in (29, 30, 31):
        assert (MIGRATIONS / f"{number}.surrealql").is_file()
        assert (MIGRATIONS / f"{number}_down.surrealql").is_file()


def test_mode_and_seed_migrations_contain_the_local_features() -> None:
    notebook_mode = (MIGRATIONS / "29.surrealql").read_text()
    assert "DEFINE FIELD IF NOT EXISTS mode ON TABLE notebook" in notebook_mode
    assert 'DEFAULT "general"' in notebook_mode
    assert (
        "REMOVE FIELD IF EXISTS mode ON TABLE notebook"
        in (MIGRATIONS / "29_down.surrealql").read_text()
    )

    seeds = (MIGRATIONS / "30.surrealql").read_text()
    for name in LEGAL_TRANSFORMATIONS + FINANCE_TRANSFORMATIONS:
        assert name in seeds
    assert "Party" in seeds and "Obligation" in seeds and "Due date" in seeds
    assert "Severity" in seeds
    assert LEGAL_DISCLAIMER in seeds
    assert FINANCE_DISCLAIMER in seeds
    assert "formula" in seeds.lower()
    down = (MIGRATIONS / "30_down.surrealql").read_text()
    for name in LEGAL_TRANSFORMATIONS + FINANCE_TRANSFORMATIONS:
        assert name in down
    assert "REMOVE FIELD IF EXISTS mode ON TABLE transformation" in down

    podcasts = (MIGRATIONS / "31.surrealql").read_text()
    assert "af_bella" in podcasts
    assert "legal_briefing" in podcasts
    assert "finance_briefing" in podcasts
    assert "default chat model" in podcasts
    podcasts_down = (MIGRATIONS / "31_down.surrealql").read_text()
    assert "legal_briefing" in podcasts_down
    assert "finance_briefing" in podcasts_down
    assert '"echo"' in podcasts_down or "echo" in podcasts_down


@pytest.mark.asyncio
async def test_episode_profile_uses_the_default_chat_model(monkeypatch) -> None:
    async def default_model() -> str:
        return "model:ollama-chat"

    async def resolve(model_id: str, max_tokens=None):
        assert model_id == "model:ollama-chat"
        return ("ollama", "llama3.2", {})

    monkeypatch.setattr(
        "open_notebook.podcasts.models.default_language_model_id", default_model
    )
    monkeypatch.setattr("open_notebook.podcasts.models._resolve_model_config", resolve)
    profile = EpisodeProfile(name="legal_briefing", default_briefing="Summarize.")
    provider, model_name, _config = await profile.resolve_outline_config()
    assert provider == "ollama"
    assert model_name == "llama3.2"


@pytest.mark.asyncio
async def test_episode_profile_without_any_model_still_errors(monkeypatch) -> None:
    async def no_default():
        return None

    monkeypatch.setattr(
        "open_notebook.podcasts.models.default_language_model_id", no_default
    )
    profile = EpisodeProfile(name="business_analysis", default_briefing="Summarize.")
    with pytest.raises(ValueError, match="no outline model configured"):
        await profile.resolve_outline_config()
