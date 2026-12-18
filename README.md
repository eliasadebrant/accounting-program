# Accounting Program

A Python desktop application for Swedish small businesses and associations.
This early version supports local accounts, sign-in, a dashboard and navigation.
Bookkeeping, journal, general ledger, chart of accounts, reports and settings
are placeholders. The interface is currently in English.

## Install and run

Use Python 3.10 or later with a compatible PySide6 release. From the project
root on Linux or macOS, run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
python -m accounting
```

On Windows, create the environment with `py -m venv .venv` and activate it
in PowerShell with `.venv\Scripts\Activate.ps1`. Then use the same install
and launch commands. The installer also provides `accounting-program`.
For a regular installation without test tools, use `python -m pip install .`.

Choose **Create an account**, register, then log in. Usernames are
case-sensitive and trimmed. Passwords retain spaces. Blank fields are rejected.
Logging out or exiting ends the session.

## Local data

On first launch the application creates `accounting.sqlite3` in Qt's
application-local data directory for `AccountingProgram`. On Linux this is
normally `~/.local/share/AccountingProgram/` or
`$XDG_DATA_HOME/AccountingProgram/` if configured.

The only table is `users`. Passwords are hashed with Argon2id. The SQLite
file itself is unencrypted. Anyone with file access can read or change it.
The old plaintext JSON accounts are not imported. Register again with fresh
passwords and change any passwords reused elsewhere. Earlier Git revisions
still contain the original credentials.

## Development

Run `python -m pytest -q` after installing the test extra. Tests use temporary
SQLite files and Qt's offscreen platform for the GUI flow.

The package lives in `src/accounting`. The entry point in `main.py` opens
the database, constructs the service and window, and runs Qt. The database
layer owns SQL and transactions. The service manages authentication and the
session. The immutable user model carries only identity fields. These layers
can run without Qt.

Each section has a module under `gui/pages`. Register new sections in
`gui/workspace.py`, keep reusable controls in `gui/widgets`, and edit
`resources/style.qss` for application-wide styling. Add business operations
to services and test them independently of the GUI.
