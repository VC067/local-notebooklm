# local-notebooklm

This is a student project based on [Open Notebook](https://github.com/lfnovo/open-notebook) v1.16.0 ([MIT License](LICENSE), Copyright (c) 2024 Luis Novo). It runs fully on your machine: Ollama for the language model and embeddings, and [Speaches](https://github.com/speaches-ai/speaches) (Kokoro for text-to-speech, faster-whisper for speech-to-text) for audio. The `LICENSE` file and its copyright notice are unchanged.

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

## Updating from upstream

`main` contains Open Notebook's git history through tag `v1.16.0` (`556f25b4ee6b84352105ab22d2cef45077a442db`). Add the upstream remote once per clone. Do not push to that remote.

```bash
git remote add upstream https://github.com/lfnovo/open-notebook.git
git fetch upstream --tags
git fetch upstream tag v1.x.y
git merge v1.x.y
```

Keep `LICENSE` intact when resolving conflicts. If `examples/docker-compose-full-local.yml` changed, re-check `docker-compose.localhost.yml`. Where the modes plug into the upstream code is noted in [`docs/PROJECT_PLAN.md`](docs/PROJECT_PLAN.md).

## Original Open Notebook README

Everything below is the original Open Notebook README. For this project, use the Quick Start above (`docker-compose.localhost.yml`), not the upstream steps.

---

<a id="readme-top"></a>

<!-- [![Contributors][contributors-shield]][contributors-url] -->
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![MIT License][license-shield]][license-url]
<!-- [![LinkedIn][linkedin-shield]][linkedin-url] -->


<!-- PROJECT LOGO -->
<br />
<div align="center">
  <a href="https://github.com/lfnovo/open-notebook">
    <img src="docs/assets/hero.svg" alt="Logo">
  </a>

  <h3 align="center">Open Notebook</h3>

  <p align="center">
    An open source, privacy-focused alternative to Google's Notebook LM!
    <br /><strong>Join our <a href="https://discord.gg/37XJPXfz2w">Discord server</a> for help, to share workflow ideas, and suggest features!</strong>
    <br />
    <a href="https://www.open-notebook.ai"><strong>Checkout our website »</strong></a>
    <br />
    Follow <a href="https://x.com/lfnovo">@lfnovo on X</a> for updates
    <br />
    <br />
    <a href="docs/0-START-HERE/index.md">📚 Get Started</a>
    ·
    <a href="docs/3-USER-GUIDE/index.md">📖 User Guide</a>
    ·
    <a href="docs/2-CORE-CONCEPTS/index.md">✨ Features</a>
    ·
    <a href="docs/1-INSTALLATION/index.md">🚀 Deploy</a>
  </p>
</div>

<p align="center">
<a href="https://trendshift.io/repositories/14536" target="_blank"><img src="https://trendshift.io/api/badge/repositories/14536" alt="lfnovo%2Fopen-notebook | Trendshift" style="width: 250px; height: 55px;" width="250" height="55"/></a>
</p>

<div align="center">
  <!-- Keep these links. Translations come from zdoc.app, which follows the current README automatically. Arabic and Turkish are hand-maintained under docs/i18n/ only because zdoc.app does not serve them; new languages are not added by hand (#1550). -->
  <a href="docs/i18n/ar/README.md" dir="rtl">العربية</a> |
  <a href="https://zdoc.app/de/lfnovo/open-notebook">Deutsch</a> | 
  <a href="https://zdoc.app/es/lfnovo/open-notebook">Español</a> | 
  <a href="https://zdoc.app/fr/lfnovo/open-notebook">français</a> | 
  <a href="https://zdoc.app/ja/lfnovo/open-notebook">日本語</a> | 
  <a href="https://zdoc.app/ko/lfnovo/open-notebook">한국어</a> | 
  <a href="https://zdoc.app/pt/lfnovo/open-notebook">Português</a> | 
  <a href="https://zdoc.app/ru/lfnovo/open-notebook">Русский</a> | 
  <a href="docs/i18n/tr/README.md">Türkçe</a> |
  <a href="https://zdoc.app/zh/lfnovo/open-notebook">中文</a>
</div>

## A private, multi-model, 100% local, full-featured alternative to Notebook LM

![New Notebook](docs/assets/asset_list.png)

In a world dominated by Artificial Intelligence, having the ability to think 🧠 and acquire new knowledge 💡, is a skill that should not be a privilege for a few, nor restricted to a single provider.

**Open Notebook empowers you to:**
- 🔒 **Control your data** - Keep your research private and secure
- 🤖 **Choose your AI models** - 20+ providers including OpenAI, Anthropic, Google, Mistral, Ollama and any OpenAI-compatible server (LM Studio, vLLM)
- 📚 **Organize multi-modal content** - PDFs, videos, audio, web pages, and more
- 🎙️ **Generate professional podcasts** - Advanced multi-speaker podcast generation
- 🔍 **Search intelligently** - Full-text and vector search across all your content
- 💬 **Chat with context** - AI conversations powered by your research
- 🌐 **Multi-language UI** - English, Bengali, Catalan, Chinese (Simplified & Traditional), French, German, Italian, Japanese, Polish, Portuguese, Russian, Spanish and Turkish

Learn more about our project at [https://www.open-notebook.ai](https://www.open-notebook.ai)

---

## 🆚 Open Notebook vs Google Notebook LM

| Feature | Open Notebook | Google Notebook LM | Advantage |
|---------|---------------|--------------------|-----------|
| **Privacy & Control** | Self-hosted, your data | Google cloud only | Complete data sovereignty |
| **AI Provider Choice** | 20+ providers, cloud or local (OpenAI, Anthropic, Google, Ollama, LM Studio, etc.) | Google models only | Flexibility and cost optimization |
| **Podcast Speakers** | 1-4 speakers with custom profiles | 2 speakers only | Extreme flexibility |
| **Content Transformations** | Custom and built-in | Limited options | Unlimited processing power |
| **API Access** | Full REST API | No API | Complete automation |
| **Deployment** | Docker, cloud, or local | Google hosted only | Deploy anywhere |
| **Citations** | Answers cite the sources, notes and insights they used | Comprehensive with sources | Research integrity |
| **Customization** | Open source, fully customizable | Closed system | Unlimited extensibility |
| **Cost** | Pay only for AI usage | Free tier + Monthly subscription | Transparent and controllable |

**Why Choose Open Notebook?**
- 🔒 **Privacy First**: Your sensitive research stays completely private
- 💰 **Cost Control**: Choose cheaper AI providers or run locally with Ollama
- 🎙️ **Better Podcasts**: Full script control and multi-speaker flexibility vs limited 2-speaker deep-dive format
- 🔧 **Unlimited Customization**: Modify, extend, and integrate as needed
- 🌐 **No Vendor Lock-in**: Switch providers, deploy anywhere, own your data

### Built With

[![Python][Python]][Python-url] [![Next.js][Next.js]][Next-url] [![React][React]][React-url] [![SurrealDB][SurrealDB]][SurrealDB-url] [![LangChain][LangChain]][LangChain-url]

## 🚀 Quick Start

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (macOS, Windows) or Docker Engine with the Compose plugin (Linux)
- An API key from an AI provider, or a local model server such as Ollama. You add it in the UI, not in config files.

### Step 1: Download docker-compose.yml
```bash
mkdir open-notebook && cd open-notebook
curl -o docker-compose.yml https://raw.githubusercontent.com/lfnovo/open-notebook/main/docker-compose.yml
```

This is the official [docker-compose.yml](docker-compose.yml) from this repository. It runs two services: `surrealdb` (the database) and `open_notebook` (UI, API and background worker).

### Step 2: Set your encryption key
Create a `.env` file next to `docker-compose.yml` and set `OPEN_NOTEBOOK_ENCRYPTION_KEY` to a long random secret you generate yourself (for example with `openssl rand -hex 32`; [other options](docs/1-INSTALLATION/docker-compose.md#step-2-set-your-encryption-key)). The shipped compose file reads it from `.env`. Editing that line in `docker-compose.yml` is a valid alternative. It encrypts the API keys you store; keep it. When neither is set, the file falls back to `change-me-to-a-secret-string` only for installs that used that placeholder. If an existing install has a custom key in its old compose file, copy that exact key into `.env` before replacing the file; do not generate a new one. That fallback is public. Replace it before you save provider keys.

> **Shared network or server?** The UI (`8502`) and API (`5055`) are published on all network interfaces and there is no password by default. If other devices can reach this machine, change those two port lines to `"127.0.0.1:8502:8502"` and `"127.0.0.1:5055:5055"`, or set `OPEN_NOTEBOOK_PASSWORD` in the same `.env` file, before starting.

### Step 3: Start services
```bash
docker compose up -d
```

Wait about 30 seconds, then open: **http://localhost:8502**

### Step 4: Connect an AI provider
1. In the sidebar, open **Models** (under Manage).
2. Find your provider (OpenAI, Anthropic, Google, etc.) and click **Add Configuration**.
3. Enter a name and your API key (local providers such as Ollama need a **Base URL** instead), then click **Add Configuration**.
4. Click **Test** on the new configuration to check the connection.
5. Click **Models**, choose a **Model Type**, tick the models to add and click **Add**. Add at least one **Language** model and one **Embedding** model.
6. Under **Default Model Assignments**, click **Auto-assign Defaults** (or pick the models yourself).

Done! Create a notebook, add a source and start chatting. Full walkthrough: [Connect a provider](docs/4-AI-PROVIDERS/index.md#connect-a-provider).

> **Need an API key?** Get one from:
> [OpenAI](https://platform.openai.com/api-keys) · [Anthropic](https://console.anthropic.com/settings/keys) · [Google](https://aistudio.google.com/app/apikey) · [Groq](https://console.groq.com/keys)
>
> Anthropic and Groq have no embedding models; pair them with a provider that does (see the [matrix](#provider-support-matrix)).

> **Want free local AI?** See the [Local Quick Start](docs/0-START-HERE/quick-start-local.md) (Ollama in Docker).

---

### 📚 More Installation Options

- **[Local AI with Ollama](docs/0-START-HERE/quick-start-local.md)** - Run models locally without API costs
- **[Docker Compose guide](docs/1-INSTALLATION/docker-compose.md)** - Settings, backups, updates, remote access
- **[From Source (Developers)](docs/1-INSTALLATION/from-source.md)** - For development and contributions
- **[Complete Installation Guide](docs/1-INSTALLATION/index.md)** - All deployment scenarios

---

### 📖 Need Help?

- **🤖 AI Installation Assistant**: [CustomGPT to help you install](https://chatgpt.com/g/g-68776e2765b48191bd1bae3f30212631-open-notebook-installation-assistant)
- **🆘 Troubleshooting**: [5-minute troubleshooting guide](docs/6-TROUBLESHOOTING/quick-fixes.md)
- **💬 Community Support**: [Discord Server](https://discord.gg/37XJPXfz2w)
- **🐛 Report Issues**: [GitHub Issues](https://github.com/lfnovo/open-notebook/issues)

---

## Star History

[![Star History Chart](https://star-history.dera.page/svg?repos=lfnovo/open-notebook&type=date&legend=top-left)](https://star-history.dera.page/#lfnovo/open-notebook&type=date&legend=top-left)


## Provider Support Matrix

Thanks to the [Esperanto](https://github.com/lfnovo/esperanto) library, we support these providers out of the box. The columns show the model types each provider offers; what you can use depends on your account.

| Provider     | LLM Support | Embedding Support | Speech-to-Text | Text-to-Speech |
|--------------|-------------|------------------|----------------|----------------|
| OpenAI       | ✅          | ✅               | ✅             | ✅             |
| Anthropic    | ✅          | ❌               | ❌             | ❌             |
| Google (GenAI) | ✅          | ✅               | ✅             | ✅             |
| Groq         | ✅          | ❌               | ✅             | ❌             |
| Mistral      | ✅          | ✅               | ✅             | ✅             |
| DeepSeek     | ✅          | ❌               | ❌             | ❌             |
| xAI          | ✅          | ❌               | ❌             | ✅             |
| OpenRouter   | ✅          | ✅               | ✅             | ✅             |
| DashScope (Qwen) | ✅          | ❌               | ❌             | ❌             |
| MiniMax      | ✅          | ❌               | ❌             | ✅             |
| Novita       | ✅          | ❌               | ❌             | ❌             |
| SiliconFlow  | ✅          | ❌               | ❌             | ❌             |
| Z.ai         | ✅          | ❌               | ❌             | ❌             |
| PayPerQ (PPQ) | ✅          | ✅               | ✅             | ✅             |
| Cohere       | ✅          | ✅               | ❌             | ❌             |
| Voyage       | ❌          | ✅               | ❌             | ❌             |
| ElevenLabs   | ❌          | ❌               | ✅             | ✅             |
| Deepgram     | ❌          | ❌               | ✅             | ✅             |
| Ollama       | ✅          | ✅               | ❌             | ❌             |
| oMLX         | ✅          | ✅               | ❌             | ❌             |
| Azure OpenAI | ✅          | ✅               | ✅             | ✅             |
| Vertex AI    | ✅          | ✅               | ❌             | ✅             |
| OpenAI Compatible* | ✅          | ✅               | ✅             | ✅             |
| Anthropic Compatible | ✅          | ❌               | ❌             | ❌             |

*Supports LM Studio and any OpenAI-compatible endpoint. Prefer the native **oMLX** provider for [oMLX](https://omlx.ai/) (Apple Silicon); see [docs/5-CONFIGURATION/omlx.md](docs/5-CONFIGURATION/omlx.md).

## ✨ Key Features

### Core Capabilities
- **🔒 Privacy-First**: Self-hosted; with local models nothing leaves your machine
- **🎯 Multi-Notebook Organization**: Manage multiple research projects seamlessly
- **📚 Universal Content Support**: PDFs, videos, audio, web pages, Office docs, and more
- **🤖 Multi-Model AI Support**: 20+ providers including OpenAI, Anthropic, Ollama, Google, LM Studio, and more
- **🎙️ Professional Podcast Generation**: Advanced multi-speaker podcasts with Episode Profiles
- **🔍 Intelligent Search**: Full-text and vector search across all your content
- **💬 Context-Aware Chat**: AI conversations powered by your research materials
- **📝 AI-Assisted Notes**: Generate insights or write notes manually

### Advanced Features
- **⚡ Reasoning Model Support**: Full support for thinking models like DeepSeek-R1 and Qwen3
- **🔧 Content Transformations**: Powerful customizable actions to summarize and extract insights
- **🌐 Comprehensive REST API**: Full programmatic access for custom integrations [![API Docs](https://img.shields.io/badge/API-Documentation-blue?style=flat-square)](http://localhost:5055/docs)
- **🔐 Optional Password Protection**: Secure public deployments with authentication
- **📊 Fine-Grained Context Control**: Choose exactly what to share with AI models
- **📎 Citations**: Get answers with proper source citations


## Podcast Feature

[![Check out our podcast sample](https://img.youtube.com/vi/D-760MlGwaI/0.jpg)](https://www.youtube.com/watch?v=D-760MlGwaI)

## 📚 Documentation

### Getting Started
- **[📖 Introduction](docs/0-START-HERE/index.md)** - Learn what Open Notebook offers
- **[⚡ Quick Start with a Cloud Provider](docs/0-START-HERE/quick-start-cloud.md)** - OpenAI, Anthropic, Google and more in 5 minutes
- **[🔧 Installation](docs/1-INSTALLATION/index.md)** - Comprehensive setup guide
- **[🎯 Run It Fully Local](docs/0-START-HERE/quick-start-local.md)** - Ollama/LM Studio, completely private

### User Guide
- **[📱 Interface Overview](docs/3-USER-GUIDE/interface-overview.md)** - Understanding the layout
- **[📚 Notebooks, Sources & Notes](docs/2-CORE-CONCEPTS/notebooks-sources-notes.md)** - Organizing your research
- **[📄 Adding Sources](docs/3-USER-GUIDE/adding-sources.md)** - Managing content types
- **[📝 Working with Notes](docs/3-USER-GUIDE/working-with-notes.md)** - Creating and managing notes
- **[💬 Chatting Effectively](docs/3-USER-GUIDE/chat-effectively.md)** - AI conversations
- **[🔍 Search](docs/3-USER-GUIDE/search.md)** - Finding information

### Advanced Topics
- **[🎙️ Podcast Generation](docs/2-CORE-CONCEPTS/podcasts-explained.md)** - Create professional podcasts
- **[🔧 Content Transformations](docs/3-USER-GUIDE/transformations.md)** - Customize content processing
- **[🤖 AI Providers](docs/4-AI-PROVIDERS/index.md)** - Connect providers and set default models
- **[🔌 MCP Integration](docs/5-CONFIGURATION/mcp-integration.md)** - Connect with Claude Desktop, VS Code and other MCP clients
- **[🔧 REST API Reference](docs/7-DEVELOPMENT/api-reference.md)** - Complete API documentation
- **[🔐 Security](docs/5-CONFIGURATION/security.md)** - Password protection and privacy
- **[🚀 Deployment](docs/1-INSTALLATION/index.md)** - Complete deployment guides for all scenarios
- **[🧭 Vision & Principles](VISION.md)** - What Open Notebook is, and where it's going
- **[🛠️ Developer Docs](docs/7-DEVELOPMENT/index.md)** - Architecture, setup, contributing, decision records

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## 🗺️ Where We're Going

Right now the focus is on making the core experience (sources, chat, search, notes, podcasts) solid across every provider and deployment, before adding new product surfaces. The bigger directions under consideration, such as multi-user support, new output formats and agents operating Open Notebook through MCP, are described in the **Horizon** section of [VISION.md](VISION.md#horizon). They are directions, not dated promises.

Explore [GitHub Discussions](https://github.com/lfnovo/open-notebook/discussions/categories/ideas) for proposed features and product ideas, and [open Issues](https://github.com/lfnovo/open-notebook/issues) for known bugs and approved work. Recent changes are in the [CHANGELOG](CHANGELOG.md).

<p align="right">(<a href="#readme-top">back to top</a>)</p>


## 📖 Need Help?
- **🤖 AI Installation Assistant**: We have a [CustomGPT built to help you install Open Notebook](https://chatgpt.com/g/g-68776e2765b48191bd1bae3f30212631-open-notebook-installation-assistant) - it will guide you through each step!
- **New to Open Notebook?** Start with our [Getting Started Guide](docs/0-START-HERE/index.md)
- **Need installation help?** Check our [Installation Guide](docs/1-INSTALLATION/index.md)
- **Want to see it in action?** Try our [Quick Start Tutorial](docs/0-START-HERE/index.md)

## 🤝 Community & Contributing

### Join the Community
- 💬 **[Discord Server](https://discord.gg/37XJPXfz2w)** - Get help, share ideas, and connect with other users
- 𝕏 **[Follow @lfnovo on X](https://x.com/lfnovo)** - Project updates and news from the maintainer
- 💡 **[GitHub Discussions](https://github.com/lfnovo/open-notebook/discussions)** - Ask questions and shape features, product direction, design, and architecture
- 🐛 **[GitHub Issues](https://github.com/lfnovo/open-notebook/issues)** - Report reproducible bugs and find approved work
- ⭐ **Star this repo** - Show your support and help others discover Open Notebook

### Contributing
We welcome contributions! We're especially looking for help with:
- **Frontend Development**: Help improve our modern Next.js/React UI
- **Testing & Bug Fixes**: Make Open Notebook more robust
- **Feature Development**: Build the coolest research tool together
- **Documentation**: Improve guides and tutorials

**Current Tech Stack**: Python, FastAPI, Next.js, React, SurrealDB

See our [Contributing Guide](CONTRIBUTING.md) for detailed information on how to get started, including our guidelines for [AI-assisted contributions](docs/7-DEVELOPMENT/contributing.md#ai-assisted-and-agent-generated-prs). To understand what we're building (and what we'll say no to), read [VISION.md](VISION.md).

<p align="right">(<a href="#readme-top">back to top</a>)</p>


## 📄 License

Open Notebook is MIT licensed. See the [LICENSE](LICENSE) file for details.


**Community Support**:
- 💬 [Discord Server](https://discord.gg/37XJPXfz2w) - Get help, share ideas, and connect with users
- 𝕏 [Follow @lfnovo on X](https://x.com/lfnovo) - Project updates and news from the maintainer
- 💡 [GitHub Discussions](https://github.com/lfnovo/open-notebook/discussions) - Ask questions and shape ideas
- 🐛 [GitHub Issues](https://github.com/lfnovo/open-notebook/issues) - Report reproducible bugs and find approved work
- 🌐 [Website](https://www.open-notebook.ai) - Learn more about the project

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[contributors-shield]: https://img.shields.io/github/contributors/lfnovo/open-notebook.svg?style=for-the-badge
[contributors-url]: https://github.com/lfnovo/open-notebook/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/lfnovo/open-notebook.svg?style=for-the-badge
[forks-url]: https://github.com/lfnovo/open-notebook/network/members
[stars-shield]: https://img.shields.io/github/stars/lfnovo/open-notebook.svg?style=for-the-badge
[stars-url]: https://github.com/lfnovo/open-notebook/stargazers
[issues-shield]: https://img.shields.io/github/issues/lfnovo/open-notebook.svg?style=for-the-badge
[issues-url]: https://github.com/lfnovo/open-notebook/issues
[license-shield]: https://img.shields.io/github/license/lfnovo/open-notebook.svg?style=for-the-badge
[license-url]: https://github.com/lfnovo/open-notebook/blob/main/LICENSE
[linkedin-shield]: https://img.shields.io/badge/-LinkedIn-black.svg?style=for-the-badge&logo=linkedin&colorB=555
[linkedin-url]: https://linkedin.com/in/lfnovo
[Next.js]: https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=next.js&logoColor=white
[Next-url]: https://nextjs.org/
[React]: https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black
[React-url]: https://reactjs.org/
[Python]: https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white
[Python-url]: https://www.python.org/
[LangChain]: https://img.shields.io/badge/LangChain-3A3A3A?style=for-the-badge&logo=chainlink&logoColor=white
[LangChain-url]: https://www.langchain.com/
[SurrealDB]: https://img.shields.io/badge/SurrealDB-FF5E00?style=for-the-badge&logo=databricks&logoColor=white
[SurrealDB-url]: https://surrealdb.com/
