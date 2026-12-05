# Project plan: Legal and Finance modes

The notebook mode described below is implemented. A notebook has `mode`: `general` (the default), `legal`, or `finance`. The field is migration 29. Legal and finance transformations are migration 30. Podcast profiles that use the default chat model and Kokoro voices (`af_bella`, `am_adam`, `af_sarah`) are migration 31. Chat, source chat, and Ask receive that guidance as the `mode_guidance` variable. User text is not compiled as Jinja.

The rest of this file is the original map of the hooks. It is kept so a later upstream merge can see why the field was added.

## Where a mode should plug in

### 1. Transformations

This is the smallest hook, and it can start as data.

A transformation is a saved prompt (`open_notebook/domain/transformation.py`, table `transformation`): `name`, `title`, `description`, `prompt`, `apply_default`, and an optional `model_id`. The six built-ins (Paper Analysis, Key Insights, Dense Summary, Reflection Questions, Table of Contents, Simple Summary) are inserted by `open_notebook/database/migrations/5.surrealql`. Dense Summary is the only one with `apply_default: true`, so it is pre-selected when a source is added.

At run time, `open_notebook/graphs/transformation.py` (`run_transformation`) does three things:

1. Reads `transformation.prompt`.
2. Prepends `DefaultPrompts.transformation_instructions` when that field is set. `DefaultPrompts` is the singleton record `open_notebook:default_prompts`.
3. Renders the fixed template `prompts/transformation/execute.jinja`, passing the combined text as the `instructions` variable. The source's full text is the human message. The prompt is not compiled as a Jinja template (see the comment in that file).

The UI is Manage → Transformations (`frontend/src/app/(dashboard)/transformations/`). The API is `api/routers/transformations.py`.

For a mode, add Legal and Finance transformation rows (issue spotting, clause extraction, citation check, ratio summary, risk flags) rather than forking the graph. `apply_default` is global, so a mode-specific "run this on new sources" flag needs a later filter by the notebook's mode. The default-prompt singleton is also global: one prefix cannot mean both "write like a lawyer" and "write like an analyst". Per-notebook instructions belong in the mode field passed into the graph, not in that singleton.

### 2. Chat and ask system prompts

Notebook chat always renders `prompts/chat/system.jinja` from `open_notebook/graphs/chat.py`. The template already receives the notebook and the selected context. The role line is fixed: "cognitive study assistant". Source chat does the same with `prompts/source_chat/system.jinja` from `open_notebook/graphs/source_chat.py`. Search-style Ask uses three templates from `open_notebook/graphs/ask.py`: `prompts/ask/entry.jinja`, `prompts/ask/query_process.jinja`, and `prompts/ask/final_answer.jinja`. The final-answer template uses the same study-assistant role.

A mode should be a short, developer-authored block in those templates, selected from the notebook (for example `{% if notebook.mode == "legal" %}`), with the mode text living in the template or in a fixed map in code. Do not compile notebook description or other user text as template source.

Model choice is separate and global. `DefaultModels` (`open_notebook/ai/models.py`, record `open_notebook:default_models`) holds one chat model, one transformation model, one embedding model, and the speech models. `ModelManager.get_default_model` falls back from transformation and tools to the chat model. A first mode does not need its own models; the local Ollama model assigned in the UI covers chat and transformations, and `nomic-embed-text` covers embeddings.

`context_config` (`open_notebook/utils/context_builder.py`) only decides which sources and notes are included. It is not a persona.

### 3. Podcast profiles

Podcast style is already data.

`EpisodeProfile` and `SpeakerProfile` live in `open_notebook/podcasts/models.py` (tables `episode_profile` and `speaker_profile`). An episode profile has `default_briefing`, `num_segments`, `language`, outline and transcript model ids, and a speaker-profile reference. A speaker profile has a TTS `voice_model` and 1–4 speakers, each with `name`, `voice_id`, `backstory`, and `personality`.

`commands/podcast_commands.py` loads the profiles by name, uses `default_briefing` plus an optional briefing suffix, and calls `podcast_creator`. Outline and transcript wording come from `prompts/podcast/outline.jinja` and `prompts/podcast/transcript.jinja`, which already receive the briefing, speaker backstory and personality, language, and segment count. That command file warns against passing user or profile text into `configure("templates", ...)`, because podcast-creator would compile it as Jinja source. A Legal or Finance episode should be a new episode profile and speaker profile. Leave the podcast Jinja files shared.

Sample rows already exist in `open_notebook/database/migrations/7.surrealql`, including `business_analysis` ("Analyze the provided content from a business perspective"). That row is sample data aimed at OpenAI model names, not a mode, and its speaker voice ids are OpenAI names (`nova`, `alloy`). Upstream's local-speech doc says those profiles must be edited before local TTS. A finance mode can start from that briefing text, pointed at the local Ollama model and a Kokoro voice id such as `af_bella`. There is no legal sample profile.

UI: Podcasts → Profiles. API: `api/routers/episode_profiles.py` and `api/routers/speaker_profiles.py`.

## Suggested shape, later

1. Add an optional `mode` on `Notebook`: `general`, `legal`, or `finance`. Default `general`, so existing notebooks stay as they are.
2. Seed mode-specific transformation rows, plus one episode profile and one speaker profile per specialized mode, using the local Ollama and Speaches models.
3. Pass `notebook.mode` into the chat, source-chat, and ask templates as a fixed instruction block.
4. Keep podcast templates shared. Put the domain voice in `default_briefing` and speaker `backstory` / `personality`.

Leave content extraction alone. `ContentSettings` (`open_notebook/domain/content_settings.py`) chooses engines such as Docling, not a domain.

## Upstream

How to merge a newer Open Notebook tag is in the README section "Updating from upstream". Re-read this file after a merge: the hook points above are paths and record names as of v1.16.0 (`556f25b4ee6b84352105ab22d2cef45077a442db`). If that merge changes `examples/docker-compose-full-local.yml`, re-check `docker-compose.localhost.yml`.
