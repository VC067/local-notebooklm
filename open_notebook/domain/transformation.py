from typing import Any, ClassVar, Dict, Literal, Optional

from pydantic import Field, field_validator

from open_notebook.database.repository import ensure_record_id
from open_notebook.domain.base import ObjectModel, RecordModel
from open_notebook.exceptions import InvalidInputError


class Transformation(ObjectModel):
    table_name: ClassVar[str] = "transformation"
    nullable_fields: ClassVar[set[str]] = {"model_id"}
    name: str
    title: str
    description: str
    prompt: str
    apply_default: bool
    model_id: Optional[str] = None
    # general rows show in every notebook. legal and finance rows show only
    # in a notebook of that mode (plus the general rows).
    mode: Literal["general", "legal", "finance"] = "general"

    @field_validator("mode", mode="before")
    @classmethod
    def mode_must_be_known(cls, v):
        from open_notebook.domain.modes import require_mode

        try:
            return require_mode(v)
        except InvalidInputError as exc:
            raise InvalidInputError(
                "Transformation mode must be general, legal, or finance"
            ) from exc

    def _prepare_save_data(self) -> Dict[str, Any]:
        data = super()._prepare_save_data()
        if data.get("model_id"):
            data["model_id"] = ensure_record_id(data["model_id"])
        return data


class DefaultPrompts(RecordModel):
    record_id: ClassVar[str] = "open_notebook:default_prompts"
    transformation_instructions: Optional[str] = Field(
        None, description="Instructions for executing a transformation"
    )
