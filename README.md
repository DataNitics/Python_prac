# Python Registration Tool

A small Python tool that loads sample registration data from JSON, filters out entries without a valid email, calls `httpbin.org` with query parameters and a timeout, and writes the combined result to `output.json`.

## Project Structure

- `main.py` — main entry point that loads input, processes rows, calls the API, and writes `output.json`
- `processor.py` — filters valid registrations and shapes the payload (`name`, `topic`)
- `api_client.py` — fetches data from `https://httpbin.org/get` using `requests`
- `sample_input/registrations.json` — share-safe sample input data (`@example.com` emails)
- `requirements.txt` — pip dependencies (`requests` and its sub-dependencies)
- `output.json` — generated output file

## Setup

Create and activate a virtual environment, then install dependencies:

### Windows (PowerShell)

```powershell
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

With the virtual environment activated:

### Mock mode (no API key or network needed)

```powershell
python main.py --input sample_input/registrations.json --output output/result.json --mock
```

### Live mode

If your API requires a key, copy `.env.example` to `.env` (already ignored by Git) and set `API_KEY` in your environment:

```powershell
Copy-Item .env.example .env
$env:API_KEY = "put_your_key_here"
python main.py
```

Both modes print a summary plus the JSON result in the terminal and write the output file.
