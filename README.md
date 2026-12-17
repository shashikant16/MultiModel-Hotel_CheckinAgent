# Azure AI Travel Assistant

A command-line travel assistant that answers questions using the included travel brochures and web search through Azure OpenAI.

## Requirements

- Python
- An Azure OpenAI deployment with access to the Responses API, file search, and web search
- Azure credentials available to `DefaultAzureCredential` (for example, sign in with `az login`)

## Setup

From this directory, create and activate a virtual environment in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies and configure the environment:

```powershell
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` with your Azure OpenAI endpoint and model deployment name. Do not commit `.env`.

## Run

Run the app from this directory so it can find the `brochures` folder:

```powershell
python tools-app.py
```

Enter a question at the prompt, or type `quit` to exit.

## Attribution

This project is adapted from the `tools-app` lab in Microsoft's `mslearn-ai-studio` repository. The included code and brochure assets are distributed under the MIT license; see [LICENSE](LICENSE).
