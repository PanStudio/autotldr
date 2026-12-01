# Try PanTLDR in ten minutes

PanTLDR reads and renders everything on your machine. For prose it borrows one model
from any OpenAI-compatible server you can reach: LM Studio on your laptop, a llama.cpp
or Ollama node on your network, or a gateway such as LiteLLM in front of several nodes.
Only the bounded evidence pack for each run travels to that server.

## 1. Install

```bash
git clone https://github.com/PanStudio/autotldr.git
cd autotldr
uv venv --python 3.12
uv pip install -e '.[all]'
source .venv/bin/activate
pantldr --version
```

## 2. Point it at your inference server

Use a separate configuration for this trial so your usual settings stay untouched:

```bash
pantldr_try="$(mktemp -d)"
export PANTLDR_CONFIG="$pantldr_try/config.toml"
```

Pick the line that matches your setup. Without `--model`, setup prints the server's
model list so you can copy an exact ID.

```bash
# A gateway that requires a key (the key stays in the environment, never in the config)
export LITELLM_API_KEY=...
pantldr setup --base-url http://gateway-host:4000/v1 --api-key-env LITELLM_API_KEY

# A llama.cpp, vLLM, or Ollama server on another machine
pantldr setup --base-url http://inference-host:8080/v1

# LM Studio on this machine (the default)
pantldr setup
```

Then rerun setup with `--model EXACT_ID` and check the connection end to end:

```bash
pantldr doctor
```

`doctor` sends one small synthetic request. On servers that load models on demand, the
first request waits for the load; if it times out, rerun `doctor` or raise the limit with
`setup --force --timeout 300`.

## 3. Try a mixed technical package

The checkout ships small fixtures. `capacity/` holds an overview, a formula workbook, a
CSV export, an XML schema, and a note nothing else mentions:

```bash
fixtures=benchmarks/fusion/scored/fixtures
pantldr "$fixtures/capacity" --detail brief
```

Read the opening claims and follow one citation back to its source.

```bash
pantldr "$fixtures/capacity/capacity.xlsx" --detail deep
pantldr "$fixtures/greenhouse" --detail deep --budget 262144 -o "$pantldr_try/brief.html"
xdg-open "$pantldr_try/brief.html"   # macOS: open
```

Look for formula dependencies, documented assumptions, source links, and explicit gaps.

To compare models for a single run without changing the configuration:

```bash
pantldr "$fixtures/capacity" --detail brief --model ANOTHER_EXACT_ID
```

To see the native evidence with no model at all, add `--model off`.

## 4. Try your own material

```bash
pantldr --detail standard -- "/absolute/path/to/your/file-or-folder"
```

Choose material you are comfortable sending, as an evidence pack, to the server you
configured.

## If you hit a snag

- **Cannot reach the server:** check the base URL from this machine with
  `curl BASE_URL/models`.
- **HTTP 401:** export the variable named by `--api-key-env` in the current shell.
- **Model not listed:** copy an ID from the list in the error message.
- **Budget too small:** increase `--budget` to at least the minimum shown in the error.
- **A claim seems wrong:** inspect its citation and compare with `--model off`. A valid
  citation is not proof that the model's interpretation is right.

When finished, run `unset PANTLDR_CONFIG` to return to your usual configuration.
