# Python Registration Tool

A small Python tool that loads sample registration data from JSON, filters out entries without a valid email, calls `httpbin.org` with query parameters and a timeout, and writes the combined result to `output.json`.

## Project Structure

- `src/main.py` — main entry point that loads input, processes rows, calls the API, and writes `output.json`
- `src/processor.py` — filters valid registrations and shapes the payload (`name`, `topic`)
- `src/api_client.py` — fetches data from `https://httpbin.org/get` using `requests`
- `notebooks/registration_tool.ipynb` — Jupyter Notebook walkthrough of the same workflow (mock mode)
- `sample_input.json` — share-safe sample input data (`@example.com` emails)
- `sample_input/registrations.json` — same share-safe sample input in a subfolder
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
python src/main.py --input sample_input.json --output output/result.json --mock
```

### Live mode

If your API requires a key, copy `.env.example` to `.env` (already ignored by Git) and set `API_KEY` in your environment:

```powershell
Copy-Item .env.example .env
$env:API_KEY = "put_your_key_here"
python src/main.py
```

Both modes print a summary plus the JSON result in the terminal and write the output file.

## Expected Output

Running in mock mode prints:

```text
Processed 5 registrations -> 3 valid (mock mode).
Saved result to output\result.json
```

And writes `output/result.json`:

```json
{
  "mode": "mock",
  "valid_count": 3,
  "registrations": [
    {
      "name": "Aarav Sharma",
      "topic": "AI Agents"
    },
    {
      "name": "Rohan Gupta",
      "topic": "Cloud Deployment"
    },
    {
      "name": "Kabir Nair",
      "topic": "Open Innovation"
    }
  ],
  "api_echo": {
    "url": "https://httpbin.org/get (mock)",
    "args": {
      "event": "Solo Leveling Hackathon",
      "valid_count": "3"
    }
  }
}
```

## API / Mock API Note

- **Mock mode (`--mock`)**: Returns a local sample response with no network call and no `API_KEY` required, so reviewers can run and verify the project offline.
- **Live mode (default)**: Sends a GET request to `https://httpbin.org/get` with query params and a 10-second timeout. If `API_KEY` is set in the environment, it is sent as an `Authorization: Bearer <API_KEY>` header. No keys are committed to this repository (see `.env.example`).
