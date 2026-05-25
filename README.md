# Piru Watcher

Small service that connects to Piru, detects active alerts and automatically ACKs each new alert once.

It does not call the NOC engine, does not use runbooks and does not create Jira tickets.

## Environment

Create `.env` with:

```text
PIRU_URL=https://piru.cedi.com.ar
PIRU_STORAGE_PATH=piru_storage.json
PIRU_INTERVAL_SECONDS=5
```

## Install

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/playwright install chromium
```

## Initial Session

```bash
.venv/bin/python -m app.services.save_piru_session
```

Complete Microsoft SSO in the opened browser. The session is saved to `piru_storage.json`, which is ignored by Git.

## Run

```bash
.venv/bin/python -m app.services.piru_watcher
```

## Tests

```bash
python -m unittest
```
