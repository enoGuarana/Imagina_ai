# Imagina AI · Creative workshop operations

> **The problem:** Keep each creative activity traceable from drawing intake to return. The local app stores anonymous workshop codes, artwork pairs and current status in SQLite.
>
> **See it:** [Desktop dashboard](docs/screenshots/dashboard-desktop.png) · [Record screen](docs/screenshots/record-desktop.png) · [Mobile dashboard](docs/screenshots/dashboard-mobile.png) · [Source code](https://github.com/enoGuarana/Imagina_ai)

## What works

- Add and correct records in a local Streamlit interface backed by SQLite.
- Filter by date and relevant operational fields; export the current selection to CSV.
- Switch to **Explore demo** to inspect fictional examples without writing them to the operational database.
- Duplicate submissions are ignored. CSV imports, where available, are validated as a batch before saving.

## Metrics and evidence

Recorded activities, returned activities, return rate and operator-entered facilitation minutes. Records are not unique children. Indicators follow the selected date and filters and reflect the current record state. They are calculated from local operator-entered data; there is no independent organizational audit. A missing record does not prove that no activity occurred.

**Limits:** AI generation is not integrated. Facilitators upload a manually produced or reviewed external result. No claim about children’s psychological outcomes or NGO deployment.

## Run locally

Python 3.12+ is recommended. Validated on Python 3.14.

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m streamlit run app.py --server.address 127.0.0.1
```

Open the local URL printed by Streamlit, usually http://127.0.0.1:8501. The database starts empty at `data/operations.sqlite3`. Set `APP_DB` to use another path; back up the database with the app stopped.

## Data handling and next steps

Images are JPEG-normalized locally, stripped of metadata and stored in SQLite. Use workshop codes instead of names; upload only with facilitator permission. The CSV contains activity metadata, not the images. This is a local operator prototype. Shared or internet use still requires authentication, role-based access, managed persistence, backups and a retention policy. No production deployment is confirmed.

## Screens

The screenshots use **fictional demo records**:

![Desktop impact dashboard](docs/screenshots/dashboard-desktop.png)

![Add or edit record](docs/screenshots/record-desktop.png)

[Mobile dashboard](docs/screenshots/dashboard-mobile.png)

## Run the existing checks

```powershell
.venv/Scripts/python -m pip install -r requirements-dev.txt
.venv/Scripts/python -m pytest -q
```

The checks cover persistence, duplicate submissions, corrections, atomic imports, date and numeric validation, metric formulas, CSV export and the Streamlit flow. The workshop app also checks image validation and storage. Test databases are temporary.
