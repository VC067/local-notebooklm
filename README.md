# local-notebooklm

This is a student project based on [Open Notebook](https://github.com/lfnovo/open-notebook) v1.16.0 ([MIT License](LICENSE)). It runs fully on your machine: Ollama for the language model and embeddings, and [Speaches](https://github.com/speaches-ai/speaches) (Kokoro for text-to-speech, faster-whisper for speech-to-text) for audio.

## What this adds

- Notebook modes: General, Legal, and Finance. General is the default.
- Six legal tools and six finance tools. Legal: clause inventory, contract risk flags, defined-terms glossary, obligations and deadlines, case and statute citations, and version compare. Finance: risk-factor and management-discussion digest, earnings brief, financial statement tables, ratio analysis, period-over-period comparison, and KPI, guidance, and covenant extraction.
- Legal and finance audio overviews. In the app these are podcast profiles named `legal_briefing` and `finance_briefing`.
- An optional Gemini testing path. Ollama stays the default. Gemini sends document text to Google, so it is for testing only.

Legal and finance answers quote the source and end with a short note that they are a study aid, not legal or financial advice.

## Quick Start

Do these steps in order, from a terminal, in the project folder. Every command below uses `docker-compose.localhost.yml`. That file builds the app from this repository, so the modes and tools above are included. It does not download the upstream published image. Published ports listen only on `127.0.0.1`.

### 1. Get the code

Either download the ZIP or clone.

ZIP: on the GitHub page, click **Code**, then **Download ZIP**. Unzip it. The folder is named `local-notebooklm-main`. Open a terminal there:

```bash
cd local-notebooklm-main
```

Or clone, then enter the folder:

```bash
git clone https://github.com/VC067/local-notebooklm.git
cd local-notebooklm
```

Stay in that folder for every command below. You should see a file named `docker-compose.localhost.yml` if you run `ls`.

### 2. Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) is installed and **running** (the whale icon is steady, not still starting).
- About 16 GB of RAM. CPU-only is enough for the small model below.
- About 10 GB of free disk for the models, plus a few GB for the first image build.
- The first `docker compose ... up -d` builds the app image. That can take several minutes and the terminal looks busy. Wait until the command returns.

Optional, before you save any provider in the UI: create `.env` in this folder so stored credentials use your own key.

```bash
printf 'OPEN_NOTEBOOK_ENCRYPTION_KEY=%s\n' "$(openssl rand -hex 32)" > .env
```

If `openssl` is not installed, skip this. The app still starts. The Models page will warn that the example key is in use.

### 3. Start

```bash
docker compose -f docker-compose.localhost.yml up -d
```

When it finishes, open http://localhost:8502 (the same page as http://127.0.0.1:8502). The API is http://127.0.0.1:5055. Leave the containers running.

### 4. Download the models

These run inside the containers. Each download can take a few minutes.

```bash
docker compose -f docker-compose.localhost.yml exec ollama ollama pull llama3.2
docker compose -f docker-compose.localhost.yml exec ollama ollama pull nomic-embed-text
docker compose -f docker-compose.localhost.yml exec speaches uv tool run speaches-cli model download speaches-ai/Kokoro-82M-v1.0-ONNX
docker compose -f docker-compose.localhost.yml exec speaches uv tool run speaches-cli model download Systran/faster-whisper-small
```

`llama3.2` is the small language model. `nomic-embed-text` is the embedding model. Kokoro speaks. faster-whisper transcribes.

### 5. Register the models

In the app, open **Manage → Models**. The page title is Models.

Ollama:

1. On the **Ollama** card, click **Add Configuration**.
2. Configuration Name: `Local Ollama`. Leave API Key empty. Base URL: `http://ollama:11434`. Click **Add Configuration**.
3. On that new row, click **Models**. The dialog title is Discover Models.
4. Model Type **Language**. Check `llama3.2`. Click **Add**.
5. Click **Models** again. Model Type **Embedding**. Check `nomic-embed-text`. Click **Add**.

Speaches:

1. On the **OpenAI Compatible** card, click **Add Configuration**.
2. Configuration Name: `Local Speaches`. Leave API Key empty. Base URL: `http://speaches:8000/v1`. Click **Add Configuration**.
3. Click **Models** on that row. Model Type **TTS**. If `speaches-ai/Kokoro-82M-v1.0-ONNX` is not in the list, type that exact name in the search box and check **Add "speaches-ai/Kokoro-82M-v1.0-ONNX"**. Click **Add**.
4. Click **Models** again. Model Type **STT**. Add `Systran/faster-whisper-small` the same way.

Still on **Manage → Models**, under **Default Model Assignments**, set:

- Chat Model: `llama3.2`
- Embedding Model: `nomic-embed-text`
- Text-to-Speech Model: the Kokoro model
- Speech-to-Text Model: the faster-whisper model

Each dropdown saves when you change it. Transformation and Large Context can stay on **Use fallback (chat default)**.

### 6. Two-minute smoke test

Use a short PDF you already have.

1. **Process → Notebooks → New Notebook**. Name: `Smoke test`. Set **Mode** to **Legal**. Click **Create New Notebook**, then open the notebook.
2. In that notebook, click **Add Source**. Choose **Upload File**, pick the PDF, and click **Next** until the processing step. Check **Legal: Contract risk flags**. Click **Done**.
3. Open the source when it appears. On the **Insights** tab, wait until **Contract risk flags** shows a result. It quotes the PDF and ends with the study-aid note.
4. In the notebook's **Chat with Notebook** box, ask: `What is the main obligation in this document?` The first answer can take a minute while the model loads.
5. Optional audio overview: **Create → Podcasts → Generate Podcast**. Select the smoke-test notebook and the PDF. Episode profile: `legal_briefing`. Give the episode any name. Click **Generate**. This uses Kokoro and takes longer than the chat. Skip it if you only want the text check.

### 7. Troubleshooting

- **Port already in use.** Something else is using 8502 (the UI), 5055 (the API), 8000 (the database), 11434 (Ollama), or 8969 (Speaches). Quit that program, or stop this stack with the command in the next section, then run `up -d` again.
- **Ollama model not found.** The name in Manage → Models must match a finished download. Run `docker compose -f docker-compose.localhost.yml exec ollama ollama list`. If `llama3.2` is missing, run the pull command again, then register it under Discover Models.
- **Out of memory.** The machine ran out of RAM while the model was loading. Pull a smaller one and select it as the Chat Model: `docker compose -f docker-compose.localhost.yml exec ollama ollama pull llama3.2:1b`
- **See what failed.** `docker compose -f docker-compose.localhost.yml logs -f` Follow the log until you stop it with Ctrl+C. The containers keep running.

### 8. Stop

```bash
docker compose -f docker-compose.localhost.yml down
```

That stops the app and keeps your notebooks and downloaded models. Start again later with the same `up -d` command. You do not need to pull the models again.

## Testing with Gemini (free API key from Google AI Studio)

Ollama stays the default. Gemini is an optional path for testing, using the Google provider Open Notebook already supports.

Create a free key at [Google AI Studio](https://aistudio.google.com/app/apikey). Put it in `.env`:

```bash
GOOGLE_API_KEY=your-key-here
docker compose -f docker-compose.localhost.yml up -d
```

In Manage → Models, on the **Google AI** card, click **Add Configuration** (it can read `GOOGLE_API_KEY`). Then click **Models** on that row to open Discover Models. For chat, register a current free-tier Gemini flash model such as `gemini-2.5-flash` (the connection check uses `gemini-flash-latest` because Google retires ids). For embeddings, register `gemini-embedding-001`. Assign those as the default chat and embedding models. Discover Models is the list to trust if an id has changed.

**Gemini sends document text to Google.** Use it for testing only. Do not put confidential legal or finance documents in a notebook while a Google model is selected.

To switch back to Ollama, set the default chat, transformation, and embedding models back to `llama3.2` and `nomic-embed-text`, then clear `GOOGLE_API_KEY` in `.env` and run `docker compose -f docker-compose.localhost.yml up -d` again.

Both providers can be configured at the same time. Credentials are independent, and Manage → Models chooses the default for each job. A chat session can also pick a different model. Notebook mode does not change which provider is called.

## Features

- **Modes.** Each notebook is General, Legal, or Finance. General is the default. Legal and Finance add their own tools and a short note in chat.
- **Tools.** Six legal tools and six finance tools. Each one quotes the source and ends with a study-aid disclaimer. They are not legal or financial advice.
- **Audio overviews.** `legal_briefing` and `finance_briefing` are podcast profiles for those modes. They use the default chat model and a Kokoro voice such as `af_bella`.
- **Local by default.** Ollama answers and embeds. Speaches speaks and transcribes. The UI and API listen on this machine only.
- **Gemini, optional.** A free Google AI Studio key can be used for testing. A selected Google model sends document text to Google.

## Credit

This project is based on [Open Notebook](https://github.com/lfnovo/open-notebook) (MIT). See [LICENSE](LICENSE).
