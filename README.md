# local-notebooklm

This is a student project based on [Open Notebook](https://github.com/lfnovo/open-notebook) v1.16.0 ([MIT License](LICENSE)). It runs on your own computer. You do not need to know how to code.

## Contents

1. [What this adds](#what-this-adds)
2. [What you need](#1-what-you-need)
3. [Install Docker Desktop](#2-install-docker-desktop)
4. [Download the project](#3-download-the-project)
5. [Open a terminal in that folder](#4-open-a-terminal-in-that-folder)
6. [Start the app](#5-start-the-app)
7. [Download the AI models](#6-download-the-ai-models)
8. [Open the app](#7-open-the-app)
9. [Connect the models](#8-connect-the-models)
10. [Try it](#9-try-it)
11. [Stopping and starting next time](#10-stopping-and-starting-next-time)
12. [Common problems](#11-common-problems)
13. [Testing with Gemini](#testing-with-gemini-free-api-key-from-google-ai-studio)
14. [Features](#features)
15. [Credit](#credit)

## What this adds

- Three notebook types: General, Legal, and Finance. General is the normal one.
- Six legal tools and six finance tools. Legal tools: clause inventory, contract risk flags, defined-terms glossary, obligations and deadlines, case and statute citations, and version compare. Finance tools: risk-factor and management-discussion digest, earnings brief, financial statement tables, ratio analysis, period-over-period comparison, and KPI, guidance, and covenant extraction.
- Spoken overviews for legal and finance. In the app they are named `legal_briefing` and `finance_briefing`.
- An optional Gemini test path. The normal path stays on your computer. Gemini sends your document text to Google.

Legal and finance answers quote the document. They also say they are a study aid, not legal or financial advice.

## 1. What you need

- **16 GB of memory (RAM).** The app is heavy. 8 GB is often not enough.
- **About 15 GB of free disk space.** The first setup downloads the app and the AI models.
- **Internet** for the first setup. Later you can use it without internet, after the downloads finish.
- A Windows or Mac computer. Linux works too if you already use a terminal. This guide is written for Windows and Mac.

**Check your memory on Windows**

1. Press `Ctrl` + `Shift` + `Esc`. Task Manager opens.
2. Click **Performance**.
3. Click **Memory**.
4. Look at the top right. It should say about **16 GB** or more.

You can also open **Settings**, then **System**, then **About**. Look for **Installed RAM**.

**Check your memory on Mac**

1. Click the Apple menu in the top left.
2. Click **About This Mac**.
3. Look at **Memory**. It should say **16 GB** or more.

**Check free disk space on Windows**

1. Open **File Explorer**.
2. Click **This PC**.
3. Look under the **C:** drive. You want about **15 GB** free.

**Check free disk space on Mac**

1. Click the Apple menu.
2. Click **About This Mac**.
3. Click **More Info**, then **Storage**.

You want about **15 GB** free.

## 2. Install Docker Desktop

Docker is a program that runs this app for you, so you do not install the database or the AI tools by hand.

Download it from [Docker Desktop](https://www.docker.com/products/docker-desktop/). It is free for personal use.

### Windows

1. On that page, download **Docker Desktop for Windows**.
2. Open the downloaded installer and follow the steps.
3. If it asks to turn on **WSL 2**, click yes. WSL 2 is a Windows part Docker needs.
4. Restart the computer if it asks you to.
5. Open **Docker Desktop** from the Start menu.
6. Wait until the window says **Engine running**. This can take a few minutes the first time.
7. If Docker says virtualization is disabled, you need to turn that on in the computer's startup settings (the BIOS). Restart, enter the BIOS, enable virtualization (often called Intel VT-x or AMD-V), save, and open Docker Desktop again.

Leave Docker Desktop open while you use the app.

### Mac

1. Click the Apple menu, then **About This Mac**.
2. If it says **Chip** and then **Apple M1**, **M2**, **M3**, or **M4**, download the **Apple chip** version.
3. If it says **Processor** and **Intel**, download the **Intel chip** version.
4. Open the downloaded file. Drag **Docker** into the **Applications** folder.
5. Open **Docker** from Applications. If macOS asks you to allow it, click **Open**.
6. Wait until it says **Engine running**.

Leave Docker Desktop open while you use the app.

## 3. Download the project

1. Open the project page on GitHub: [VC067/local-notebooklm](https://github.com/VC067/local-notebooklm).
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. The file is named `local-notebooklm-main.zip`. It lands in your **Downloads** folder.

**Windows:** in File Explorer, go to **Downloads**. Right-click the zip file. Click **Extract All**. Click **Extract**. You get a folder named `local-notebooklm-main` inside Downloads.

**Mac:** open **Downloads**. Double-click the zip file. A folder named `local-notebooklm-main` appears next to it.

Remember this folder. Every later step happens inside it.

## 4. Open a terminal in that folder

A terminal is a window where you paste commands. The commands in this guide do the work. You do not need to understand them.

### Windows

1. Open the `local-notebooklm-main` folder in File Explorer.
2. Click the address bar at the top (the bar that shows the folder path).
3. Type `powershell` and press Enter.

A blue or black window opens. You are already in the right folder.

On Windows 11 you can also right-click an empty spot in the folder and click **Open in Terminal**.

### Mac

1. In Finder, go to the `local-notebooklm-main` folder.
2. Right-click the folder (or Control-click).
3. Click **New Terminal at Folder**.

If you do not see that item:

1. Open **Terminal** (press Command + Space, type `Terminal`, press Enter).
2. Type `cd ` with a space after it. Do not press Enter yet.
3. Drag the `local-notebooklm-main` folder from Finder into the Terminal window.
4. Press Enter.

### Check you are in the right folder

**Windows (PowerShell):**

```powershell
dir
```

**Mac (Terminal):**

```bash
ls
```

You should see a file named `docker-compose.localhost.yml` in the list.

If you do not see that name, you are in the wrong folder. The zip sometimes leaves an extra folder inside. Open the folder that actually contains `docker-compose.localhost.yml`, then open the terminal again.

## 5. Start the app

Copy this whole line. Paste it into the terminal. Press Enter.

This command is the same on Windows PowerShell and Mac Terminal:

```text
docker compose -f docker-compose.localhost.yml up -d
```

**What you will see**

Many lines of text. Words like Pulling, Download, Building, and Creating are normal. The first time the computer downloads and builds the app.

**How long**

The first start often takes **10 to 20 minutes**. A slow internet connection can make it longer. Leave the window open. Do not close it because it looks stuck on Building. That part is slow.

**How to know it is finished**

The lines stop. You can type again. The last lines should not say `Error`.

You can close the terminal window after that. The app keeps running.

**Optional secret key**

You can skip this. The app still starts. The Models page may warn that a shared example key is in use. That is fine for a first test.

If you want your own key, paste one of these **before** the start command, while you are in the project folder.

Windows PowerShell:

```powershell
$bytes = New-Object byte[] 32
[System.Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($bytes)
$key = -join ($bytes | ForEach-Object { $_.ToString("x2") })
Set-Content -Path .env -Value "OPEN_NOTEBOOK_ENCRYPTION_KEY=$key" -Encoding ascii
```

Mac Terminal:

```bash
printf 'OPEN_NOTEBOOK_ENCRYPTION_KEY=%s\n' "$(openssl rand -hex 32)" > .env
```

If the Mac says `openssl: command not found`, skip this step.

## 6. Download the AI models

Run these **one at a time**. Paste a line, press Enter, and wait until it finishes. Then paste the next line.

The same four commands work on Windows PowerShell and Mac Terminal. You must be in the project folder (see step 4).

First, the small language model. This is the model that writes answers.

```text
docker compose -f docker-compose.localhost.yml exec ollama ollama pull llama3.2
```

Success looks like a short table and the word `success`. It can take several minutes.

Second, the embedding model. This one helps search.

```text
docker compose -f docker-compose.localhost.yml exec ollama ollama pull nomic-embed-text
```

Success looks the same: the word `success`.

Third, the voice model. This one reads text out loud.

```text
docker compose -f docker-compose.localhost.yml exec speaches uv tool run speaches-cli model download speaches-ai/Kokoro-82M-v1.0-ONNX
```

Success means the lines stop and you can type again, with no `Error` line.

Fourth, the speech-to-text model. This one turns audio into text.

```text
docker compose -f docker-compose.localhost.yml exec speaches uv tool run speaches-cli model download Systran/faster-whisper-small
```

Success looks the same: the cursor comes back and there is no `Error` line.

## 7. Open the app

Open a web browser. Chrome, Edge, Firefox, or Safari are all fine.

Click the address bar. Type this and press Enter:

```text
http://localhost:8502
```

Do not add `www`. You should see the app. The same page is `http://127.0.0.1:8502`.

If the page does not load, go to [Common problems](#11-common-problems).

## 8. Connect the models

Stay in the browser. Use the left sidebar.

1. Under **Manage**, click **Models**. The page title is **Models**.
2. Find the **Ollama** card. Click **Add Configuration**.
3. Configuration Name: `Local Ollama`. Leave **API Key** empty. Base URL: `http://ollama:11434`. Click **Add Configuration**.
4. On the new **Local Ollama** row, click **Models**. A window titled **Discover Models** opens.
5. Set **Model Type** to **Language**. Tick `llama3.2`. Click **Add**.
6. Click **Models** again. Set **Model Type** to **Embedding**. Tick `nomic-embed-text`. Click **Add**.
7. Scroll to the **OpenAI Compatible** card. Click **Add Configuration**.
8. Configuration Name: `Local Speaches`. Leave **API Key** empty. Base URL: `http://speaches:8000/v1`. Click **Add Configuration**.
9. On the **Local Speaches** row, click **Models**.
10. Set **Model Type** to **TTS**. If you do not see `speaches-ai/Kokoro-82M-v1.0-ONNX` in the list, type that exact name in the box that says **Search or type a model name...**. Tick **Add "speaches-ai/Kokoro-82M-v1.0-ONNX"**. Click **Add**.
11. Click **Models** again. Set **Model Type** to **STT**. Add `Systran/faster-whisper-small` the same way. Click **Add**.
12. At the top of the same page, find **Default Model Assignments**.
13. Set **Chat Model** to `llama3.2`.
14. Set **Embedding Model** to `nomic-embed-text`.
15. Set **Text-to-Speech Model** to the Kokoro model.
16. Set **Speech-to-Text Model** to the faster-whisper model.

Each box saves as soon as you change it. You do not need a Save button.

**Transformation Model** and **Large Context Model** can stay on **Use fallback (chat default)**.

## 9. Try it

Use a short PDF you already have. A one- or two-page file is enough.

1. In the left sidebar, under **Process**, click **Notebooks**.
2. Click **New Notebook**.
3. Name: `Smoke test`. Set **Mode** to **Legal**. Click **Create New Notebook**.
4. Open that notebook.
5. Click **Add Source**.
6. Click **Upload File**. Choose your PDF.
7. Click **Next** until you see a list under **Transformations (Optional)**.
8. Tick **Legal: Contract risk flags**.
9. Click **Done**.
10. Wait until the PDF appears. Open it.
11. Click the **Insights** tab. Wait until **Contract risk flags** shows text. The first run can take a minute. The text should quote your PDF and end with a study-aid note.
12. In the box labeled **Chat with Notebook**, type: `What is the main obligation in this document?` Press Enter. The first answer can take a minute while the model wakes up.

Optional spoken overview. You can skip this.

1. In the left sidebar, under **Create**, click **Podcasts**.
2. Click **Generate Podcast**.
3. Tick the box next to **Smoke test** so the PDF is included.
4. Under **Episode Settings**, set **Episode profile** to `legal_briefing`.
5. Type any **Episode name**.
6. Click **Generate**.

This uses the Kokoro voice and takes longer than the chat.

## 10. Stopping and starting next time

To stop, open a terminal in the project folder (step 4) and paste:

```text
docker compose -f docker-compose.localhost.yml down
```

This command is the same on Windows and Mac. Your notebooks and downloaded models stay on the computer.

To start again later:

1. Open Docker Desktop and wait until it says **Engine running**.
2. Open a terminal in the project folder.
3. Paste the start command from step 5.
4. Open `http://localhost:8502`.

The second start is much faster. Do not download the models again.

## 11. Common problems

**Docker is not running**

The terminal says it cannot connect to Docker, or `docker` is not recognized. Open **Docker Desktop**. Wait until it says **Engine running**. Paste the command again.

**The port is already allocated**

Docker says a port is already allocated, or a port is already in use. Another program is using 8502, 5055, 8000, 11434, or 8969. Quit that program. Or stop this app with the command in step 10, then start it again.

**Model not found**

The app cannot find `llama3.2` or another model. In the project folder, paste:

```text
docker compose -f docker-compose.localhost.yml exec ollama ollama list
```

If `llama3.2` is not in the list, run the pull command from step 6 again. Wait for `success`. Then go back to **Manage → Models**, click **Models** on **Local Ollama**, and add it again.

**The computer is slow or frozen**

The model is too big for the memory you have. Stop the app (step 10). Start it again. Then paste this smaller model:

```text
docker compose -f docker-compose.localhost.yml exec ollama ollama pull llama3.2:1b
```

Wait for `success`. In **Manage → Models**, add `llama3.2:1b` as a **Language** model, the same way you added `llama3.2`. Then set **Chat Model** to `llama3.2:1b`.

**The page does not open**

Wait one minute. The app may still be starting. Refresh the browser. Check that the address is exactly `http://localhost:8502`. Check that Docker Desktop says **Engine running**. If it still fails, save the logs below and look for the word Error.

**Save logs to send to the owner**

Open a terminal in the project folder. Paste this. It is the same on Windows and Mac.

```text
docker compose -f docker-compose.localhost.yml logs > logs.txt
```

A file named `logs.txt` appears in the project folder. Send that file. It can be long. That is normal.

## Testing with Gemini (free API key from Google AI Studio)

You can skip this. The normal setup uses models on your computer.

Gemini is only for testing. **It sends your document text to Google.** Do not use it for private legal or finance files.

1. Create a free key at [Google AI Studio](https://aistudio.google.com/app/apikey).
2. In the project folder, add the key to `.env`. Replace `your-key-here` with your real key.

Windows PowerShell:

```powershell
Add-Content -Path .env -Value "GOOGLE_API_KEY=your-key-here"
```

Mac Terminal:

```bash
echo 'GOOGLE_API_KEY=your-key-here' >> .env
```

3. Start the app again with the command from step 5. If it is already running, that same command is enough.
4. Open **Manage → Models**. On the **Google AI** card, click **Add Configuration**. Leave the key blank if the page already sees `GOOGLE_API_KEY`. Click **Add Configuration**.
5. On that row, click **Models**. The window title is **Discover Models**.
6. For chat, add a current free Gemini flash model, such as `gemini-2.5-flash`. The connection test uses `gemini-flash-latest` because Google retires names. Trust the names Discover Models shows.
7. Add the embedding model `gemini-embedding-001`.
8. Under **Default Model Assignments**, set **Chat Model** and **Embedding Model** to those Google models.

To go back to the local models, set **Chat Model** to `llama3.2` and **Embedding Model** to `nomic-embed-text`. Then delete the `GOOGLE_API_KEY` line from `.env` and run the start command again.

You can keep both setups. **Default Model Assignments** chooses which one the app uses. A chat can also pick a different model. The notebook mode does not change that choice.

## Features

- **Modes.** A notebook is General, Legal, or Finance. Legal and Finance add their own tools and a short note in chat.
- **Tools.** Six legal tools and six finance tools. Each one quotes the source and ends with a study-aid note.
- **Spoken overviews.** `legal_briefing` and `finance_briefing` use the chat model and a Kokoro voice such as `af_bella`.
- **On your computer.** Answers and search use Ollama. Voice uses Speaches. The app listens only on this machine.
- **Gemini, optional.** A free Google key can be used for testing. A Google model sends document text to Google.

## Credit

This project is based on [Open Notebook](https://github.com/lfnovo/open-notebook) (MIT). See [LICENSE](LICENSE).
