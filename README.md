# WebScrape GUI — PySide6 Desktop App

Cross‑platform desktop GUI to collect **public business information** from modular sources.  
Built with **Python + PySide6 (Qt)**, pluggable adapters, and safe threading.

> ⚠️ Only scrape *publicly available* data and comply with each site's Terms of Service and robots.txt.

## Features
- **GUI**: search parameters, source picker, **Start / Stop**, progress, logs
- **Modular adapters**: add new sources via `adapters/*.py`
- **Threaded workers** (QThread) to keep UI responsive
- **Results table** + **Export CSV**
- **Structured logging** in UI and to file
- **Configurable rate limiting** and polite delays

## Quickstart
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
python -m app
```

## Packaging
```bash
# Example with PyInstaller
pip install pyinstaller
pyinstaller --noconsole --name WebScrapeGUI --add-data "assets:assets" app/__main__.py
# Dist output in ./dist/WebScrapeGUI
```

## Add a new source
1. Copy `adapters/source_template.py` → `adapters/my_source.py`  
2. Implement `name`, `search()`, `stop()` using the provided interface.  
3. Register it in `app/main_window.py` under `self.sources` mapping.

## Project Structure
```
app/
  __main__.py           # Entry point
  main_window.py        # PySide6 UI
  worker.py             # QThread worker orchestrator
  models.py             # Data model (ResultItem)
  utils.py              # Logging & helpers
  adapters/
    base.py             # Base adapter interface
    source_a.py         # Example adapter A (dummy)
    source_b.py         # Example adapter B (dummy)
    source_c.py         # Example adapter C (dummy)
    source_template.py  # Template for new sources
assets/
  app.css               # Tiny CSS for Qt style
requirements.txt
README.md
```

## Notes
- This repo ships **dummy** adapters to demonstrate flow. Replace with real scrapers for the approved sources.
- Respect rate limits and add **randomized delays** in adapters.
- Consider adding proxies only if permitted by the target's policy.
