# Logistics Management System

**COMP3500SEF Course Project** · **7-Member Team**

🚚 A web application for managing **shipments**, **inventory**, **hubs**, delivery confirmation and tracking enquiries.

🎯 Goal: A working MVP supported by requirements, design, implementation and testing evidence.

## Final Presentation

The team's final presentation materials for COMP3500SEF are linked below. They are
hosted on external services, so access depends on Zoom and Canva.

| Material | Link | Description |
| :--- | :--- | :--- |
| Presentation video | [Watch the recorded presentation on Zoom](https://zoom.us/clips/share/WHnUWigMSOCpBS0TNUdlYg) | Recording of the group presentation. |
| Slide deck | [View the final slides on Canva](https://canva.link/doiyjomi719d8z4) | Slides used in the final presentation. |

These links are added on the `final-presentation` branch so the presentation
materials can be reviewed and then merged into `main`.

## 📊 Current Status

🚀 The React frontend and Python backend share SQLite persistence for login, inventory, shipment creation and status updates. The final presentation demonstrates the completed MVP; the remaining logistics modules listed below were deliberately left out of scope.

| Component | Status | Delivered in the final MVP | Remaining work / scope note |
| :--- | :---: | :--- | :--- |
| Frontend | 🟢 Done | React/TypeScript screens for sign in, orders, inventory and waybills, connected to Python/SQLite; empty, loading and error states; one-command Windows startup | Out of scope: registration, tracking timeline UI, dispatch, signatures and dashboard |
| Backend | 🟢 Done | Python standard-library HTTP server with SQLite users, salted PBKDF2 hashes, Bearer-token writes, atomic stock deduction (HTTP 409 on over-stock), three-status flow, tracking events and schema v1.2 persistence | Production session management and role permissions were not in the MVP scope |
| Database | 🟢 Done | SQLite schema v1.2 (`users`, `hubs`, `items`, `shipments`, `shipment_items`, `tracking_events`), Hong Kong seed data, migration and backup tools | Alternative database engines were not evaluated |
| Tests | 🟢 Done | 99 Python, 15 frontend and 7 startup tests pass; lint and production build are clean; manual demo cases TC-005 → TC-002 → TC-003 → TC-004 with screenshots; Docker health check via CI | Automated browser regression and registration test TC-001 remain outside the delivered scope |
| Delivery | 🟢 Done | Source files, team documentation, internal v0.1 release notes, user manual, Dockerfile and GitHub Actions build/test workflow; final presentation recorded and slides published | Production deployment and release automation remain future work |

> ✅ **Final status:** The delivered scope was demonstrated in the final presentation and verified by the [P3 pre-presentation regression report](docs/ui/docs/test/regression-report-p3.md): 99 Python, 15 frontend and 7 startup tests passed, lint and build were clean, and the manual demo flow passed on a fresh database. Docker was checked through CI.

> ⚠️ **Backend Note:** Loads `database/schema.sql` into SQLite on first start. Automatic initialization requires an unversioned database with no user-defined schema objects. An incomplete database or unsupported schema version stops startup before the server listens or adds the demo account, preserving existing data. Back up and inspect a rejected database; startup does not repair or rebuild it.

> ℹ️ **Frontend & DB Note:** The frontend calls the same API under `/api`. Orders and waybills show the same `shipments` records. Creating a waybill deducts stock in one SQLite transaction; status options match schema v1.2: `pending`, `shipped`, `delivered`. The backend adds a `demo` user with a salted PBKDF2 password hash on first start if that account is missing, including for existing v1.1 databases.

## Documentation

- [Final presentation](#final-presentation): links to the recorded presentation
  video and the final slide deck.
- [Operation guide](#operation-guide): how to run the project locally —
  requirements, one-command Windows startup, manual frontend/backend startup,
  Docker, demo accounts, tests and database checks.
- [User manual](docs/guides/USER_MANUAL.md): how to use the running app — sign in,
  inventory, orders, waybills, shipment statuses and troubleshooting.
- [Contributing guide](docs/guides/CONTRIBUTING.md): task setup, local development,
  browser editing and the branch/PR workflow.
- [Team Code of Conduct](docs/guides/CODE_OF_CONDUCT.md): proposed responsibilities,
  communication, academic integrity and concern handling; awaiting team agreement.
- [Project record](docs/PROJECT.md): member responsibilities, provisional
  milestones and task, progress and decision templates.
- [Internal release v0.1](docs/guides/RELEASE_NOTES_v0.1.md): the tagged v0.1
  snapshot and its repeatable test procedure.
- [Former code-template document](docs/guides/CODE.md): navigation retained for
  older links.
- [Database guide](database/README.md): v1.1 migration, backup, restore and integrity checks.
- [P2 mockup plan](docs/ui/p2-mockups.md): current screen scope, proposed designs
  and usability/handover checklists; design assets and reviews are pending.
- [Manual test plan](docs/ui/docs/test/test-cases.md): current workflow cases and
  future feature blockers; execution results are in the P3 regression report.
- [P3 regression report](docs/ui/docs/test/regression-report-p3.md): automated and
  manual results for the final presentation demo flow.

## 📦 Repository Layout

```text
.
├── .github/ 🔧
│   ├── pull_request_template.md
│   └── workflows/ 🔄
│       └── ci.yml
├── .gitignore
├── Dockerfile 🐳
├── README.md 📄
├── docs/ 📚
│   ├── PROJECT.md 📝
│   ├── USER_STORIES.md 📋
│   ├── WIREFRAMES.md 🖼️
│   ├── openapi.yaml 🔌
│   ├── ui/ 🎨
│   └── guides/ 📖
│       ├── USER_MANUAL.md 📘
│       ├── CODE_OF_CONDUCT.md 📜
│       ├── CONTRIBUTING.md 🤝
│       ├── RELEASE_NOTES_v0.1.md 🏷️
│       └── CODE.md 💻
├── frontend/ 🎨
│   ├── src/ ⚛️
│   ├── tests/ 🧪
│   └── package.json 📦
├── backend/ ⚙️
│   └── server.py 🐍
├── database/ 🗄️
│   └── schema.sql 🛢️
└── tests/ 🧪
├── test_backend.py 🐍
└── test_example.py 🐍
```

### 🔗 Key Files & Links

Every path in the tree above is linked below. **File** rows open the source;
**Folder** rows open the directory view. Descriptions are a quick orientation —
see [Documentation](#documentation) and the linked guides for full detail.

| Path | Link | Type | Description |
| :--- | :---: | :---: | :--- |
| `.github/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/.github) | Folder | GitHub-side configuration: the pull request template and CI workflow definitions. |
| `.github/pull_request_template.md` | [View](.github/pull_request_template.md) | File | Required PR checklist: linked task, validation evidence, documentation updates, external sources / AI attribution, and approval from another member. |
| `.github/workflows/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/.github/workflows) | Folder | GitHub Actions workflow definitions for automated build and test. |
| `.github/workflows/ci.yml` | [View](.github/workflows/ci.yml) | File | `Build and Test` CI on pushes and PRs to `main`: Python unittest, frontend lint / test / build, Windows startup suite, Docker image build and container health check. |
| `.gitignore` | [View](.gitignore) | File | Root-level ignore rules for generated files, installed dependencies and local databases. |
| `Dockerfile` | [View](Dockerfile) | File | Builds the backend from `python:3.12-slim`, exposes port 8000 and runs `backend/server.py` with `LMS_HOST=0.0.0.0`. |
| `README.md` | [View](README.md) | File | This document: project overview, current status, documentation index, repository layout and local run instructions. |
| `docs/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/docs) | Folder | Requirements, design and planning documents: user stories, wireframes, ER diagram, OpenAPI spec, project record, UI plans and team guides. |
| `docs/PROJECT.md` | [View](docs/PROJECT.md) | File | Project record: member responsibilities, provisional milestones and task / progress / decision templates. |
| `docs/USER_STORIES.md` | [View](docs/USER_STORIES.md) | File | User stories describing the intended system behaviour. |
| `docs/WIREFRAMES.md` | [View](docs/WIREFRAMES.md) | File | Screen wireframes and layout notes. |
| `docs/openapi.yaml` | [View](docs/openapi.yaml) | File | HTTP API contract for the backend endpoints. |
| `docs/ui/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/docs/ui) | Folder | UI mockups, test cases, regression reports and screenshot evidence. |
| `docs/guides/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/docs/guides) | Folder | Team and product guides moved here from the repository root; see the individual files below. |
| `docs/guides/USER_MANUAL.md` | [View](docs/guides/USER_MANUAL.md) | File | End-user walkthrough of the running app, formerly `USER_MANUAL.md` at the root. |
| `docs/guides/CODE_OF_CONDUCT.md` | [View](docs/guides/CODE_OF_CONDUCT.md) | File | Proposed team responsibilities and conduct, formerly `CODE_OF_CONDUCT.md` at the root. |
| `docs/guides/CONTRIBUTING.md` | [View](docs/guides/CONTRIBUTING.md) | File | Task setup and PR workflow, formerly `CONTRIBUTING.md` at the root. |
| `docs/guides/RELEASE_NOTES_v0.1.md` | [View](docs/guides/RELEASE_NOTES_v0.1.md) | File | Internal v0.1 release notes, formerly `RELEASE_NOTES_v0.1.md` at the root. |
| `docs/guides/CODE.md` | [View](docs/guides/CODE.md) | File | Former code-template navigation, formerly `CODE.md` at the root. |
| `frontend/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/frontend) | Folder | React + TypeScript + Vite client application, with its own README and lockfile. |
| `frontend/src/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/frontend/src) | Folder | Application source: pages, components, API layer, hooks, stores and type definitions. |
| `frontend/tests/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/frontend/tests) | Folder | TypeScript suites covering API workflows and UI regression (`*.test.ts`). |
| `frontend/package.json` | [View](frontend/package.json) | File | Frontend dependencies and the `dev`, `test`, `lint`, `build` and `preview` scripts; requires Node.js >= 22.12. |
| `backend/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/backend) | Folder | Python backend source; the `lms.db` SQLite file is created here at runtime. |
| `backend/server.py` | [View](backend/server.py) | File | Standard-library HTTP server serving `/api`: login, shipments, inventory, tracking events and schema v1.2 SQLite persistence. |
| `database/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/database) | Folder | Database schema, migration / backup tool (`db_manager.py`) and database guide. |
| `database/schema.sql` | [View](database/schema.sql) | File | SQLite schema v1.2 (`users`, `hubs`, `items`, `shipments`, `shipment_items`, `tracking_events`) with Hong Kong seed data. |
| `tests/` | [Browse](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/tree/main/tests) | Folder | Python `unittest` suites for the backend API, database and Windows startup script, plus the freight example. |
| `tests/test_backend.py` | [View](tests/test_backend.py) | File | Backend HTTP API tests: health, seeded shipments, stock deduction, tracking events, restart persistence and listen address. |
| `tests/test_example.py` | [View](tests/test_example.py) | File | Sample `calc_freight` examples covering positive, zero and negative weight. |

> ℹ️ The tree above lists `test_backend.py` and `test_example.py` directly beneath `tests/`; both files live at the paths shown in the table.

## Operation Guide

This is the single place for **how to run the group project**. It pulls together
the requirements, startup options, demo sign-in accounts, test commands and
database checks that were previously spread across several documents. Once the
app is running, see the [User Manual](docs/guides/USER_MANUAL.md) for a walkthrough of the
screens (sign in, inventory, orders, waybills and shipment statuses).

| I want to… | Go to |
| :--- | :--- |
| Check what needs installing | [Requirements](#requirements) |
| Start everything on Windows in one command | [One-command Windows startup](#one-command-windows-startup) |
| Start frontend and backend separately | [Frontend](#frontend) and [Backend](#backend) |
| Run the backend in Docker | [Backend in Docker](#backend-in-docker) |
| Sign in with a demo account | [Demo accounts](#demo-accounts) |
| Run the test suites | [Tests](#tests) |
| Inspect, migrate or back up the database | [Optional database check](#optional-database-check) and the [Database guide](database/README.md) |

### Requirements

Use a browser, Python 3 and Node.js 22.12 or later. The backend and Python tests
use only the Python standard library; no Python package installation is needed.
The Python examples have been checked with
Python 3.12. Git is needed for the contribution workflow. The optional database
check also needs the SQLite command-line tool, `sqlite3`.

Run commands from the repository root, the folder containing this README.
Windows examples use `py -3`; macOS/Linux examples use `python3`. If your Python 3
installation uses another command, substitute that executable. Check that it
starts successfully before continuing:

| Environment | Check interpreter |
| --- | --- |
| Windows PowerShell | `py -3 --version` |
| macOS/Linux terminal | `python3 --version` |

### One-command Windows startup

From the repository root in Windows PowerShell 5.1 or PowerShell 7, run:

```powershell
.\start.ps1
```

Install Python 3 and Node.js 22.12 or later first. The script finds `py`, `python`
or `python3`, runs `npm ci` with the lockfile, starts both servers and opens
http://127.0.0.1:3000 after the frontend, backend and API proxy are ready.
Sign in with `demo` / `demo123`. This starts local development servers, not a
production deployment.
For the video demo, see the [named demo account setup](database/README.md#demo-accounts).

Keep the launching terminal open. Press **Enter** or **Ctrl+C** there to stop both
servers. Startup failures also clean up the processes started by the script;
logs are saved under `output/startup/`. Ports 8000 and 3000 must be free: the
script refuses an existing listener instead of reusing it or moving Vite to a
different port. It binds the local pair to `127.0.0.1` and uses `/api`, temporarily
overriding `LMS_HOST` and `VITE_API_BASE_URL` and restoring them on exit.
For regular startup, `LMS_DB_PATH` selects the database, with `backend/lms.db` as the default.

Optional switches:

- `-PythonExecutable 'C:\path\to\python.exe'`: select an interpreter; the `PYTHON`
  environment variable is also supported.
- `-SkipInstall`: reuse an existing frontend installation. Use only after a
  successful `npm ci` with the current lockfile; omit after dependency changes.
- `-NoBrowser`: start without opening a browser.

If your PowerShell execution policy blocks a downloaded script, review the file
and follow your machine's policy for running local scripts, or use the separate
frontend/backend commands below.

### Frontend

Start the Python backend as described below. Use Node.js 22.12 or later,
then run `cd frontend`, `npm ci` and `npm run dev` in a second terminal.
Open http://localhost:3000 and sign in with `demo` / `demo123`.
See the [frontend guide](frontend/README.md) for API configuration and validation.
Opening `index.html` directly does not start the React application.

### Backend

Windows PowerShell:

```powershell
py -3 backend/server.py
```

macOS/Linux:

```sh
python3 backend/server.py
```

Keep that terminal open and visit the endpoints in a browser:

| Request | Expected response |
| --- | --- |
| [GET /api/health](http://localhost:8000/api/health) | HTTP 200; `{"status": "ok", "service": "lms-backend"}` |
| [GET /api/shipments](http://localhost:8000/api/shipments) | HTTP 200; seeded shipment `HK202610001` for sender `customer_alice` |
| [GET /api/items](http://localhost:8000/api/items) | HTTP 200; seeded catalogue including `TECH-WM-001` |
| Any other GET path, for example `/missing` | HTTP 404; `{"error": "not found"}` |

Authenticated writes (`POST /api/auth/login`, `POST /api/shipments`,
`PATCH /api/shipments/{id}/status`, `POST /api/shipments/{id}/events`) are
documented in [docs/openapi.yaml](docs/openapi.yaml). Stop the server with
**Ctrl+C**. If port 8000 is already in use, stop the conflicting local server
before retrying. For an existing v1.1 database, stop the backend, run
`python database/db_manager.py backup`, then `python database/db_manager.py migrate`
and `python database/db_manager.py verify` (substitute `py -3` on Windows).
The older four-table schema is unsupported by migration; preserve a backup before
using `rebuild` if its data is disposable.

The server listens on `localhost` by default. Set `LMS_HOST` to choose another
listen address and `LMS_DB_PATH` to choose the SQLite file (default:
`backend/lms.db`). The demo account is `demo` / `demo123`; login reads `users`
and returns its id, username and role. Existing placeholder seed hashes for
other users are not login credentials. Tokens expire when the backend restarts,
while users, stock, shipments and tracking events remain in SQLite.

### Backend in Docker

With Docker installed and running, build and start the backend from the
repository root:

```sh
docker build -t logistics-system:local .
docker run --rm -p 127.0.0.1:8000:8000 logistics-system:local
```

The image sets `LMS_HOST=0.0.0.0` so the server accepts requests forwarded to
the container. The published port is accessible locally at the API URLs above.
Stop the container with **Ctrl+C**.

### Demo accounts

Open http://localhost:3000 and sign in with the built-in demo account:

| Username | Password | Role |
| :--- | :--- | :--- |
| `demo` | `demo123` | admin |

The backend adds this account on first start if it is missing. Other seed rows
(`admin_alan`, `customer_alice`, `courier_chan`) have placeholder password hashes
and are **not** sign-in credentials. Registration, password reset and role-based
pages are not implemented in this MVP.

For a local demo with named accounts, set `LMS_NAMED_DEMO_ACCOUNTS=1` before
startup. This uses a dedicated `backend/lms.db.demo` database bound to
`127.0.0.1`; see the [database guide](database/README.md#demo-accounts) for the
full account list and Windows/macOS commands. Bearer tokens are process-local,
so sign in again after a backend restart — saved data is not lost.

### Tests

Windows PowerShell:

```powershell
py -3 -m unittest discover -s tests -v
```

macOS/Linux:

```sh
python3 -m unittest discover -s tests -v
```

Expect the unittest suite to pass. The backend tests exercise health, seeded
shipments, inventory deduction, tracking events, persistence across restart and
the default/configurable listen address. They use a temporary local server on an
automatically assigned port. Three further tests cover positive, zero and
negative weight in the sample `calc_freight` function. They do not establish
coverage of the frontend or a production freight calculation.

For frontend validation, run `npm test`, `npm run lint -- --max-warnings=0`
and `npm run build` from `frontend`. The workflow suite checks the local HTTP
React API layer against a real temporary Python/SQLite server; the
[frontend guide](frontend/README.md) describes its scope and Python configuration.

On Windows, after `npm ci` in `frontend`, run
`py -3 -m unittest discover -s tests/windows -v` to check `start.ps1` with real
Python/Vite processes. The separate suite covers startup from a path with spaces,
the API proxy, occupied ports, invalid health responses, install/server failures
and process cleanup. It uses disposable database files and does not open a browser.
Ports 8000 and 3000 must be free; local tests skip if either is already in use.
GitHub Actions runs this suite in a separate Windows job.

GitHub Actions runs the Python suite for pushes and PRs targeting `main`, builds the
Docker image, starts the backend container and checks the health response through
the published port. A startup or port-mapping failure fails CI; container logs
are collected and the container is removed after the check. A separate frontend
job installs the locked dependencies and runs lint, workflow tests and a build.

### Optional database check

With the SQLite CLI installed, this command works in PowerShell and common Unix
shells. It loads the schema into a temporary, in-memory database and prints the
tables and seed records:

```sh
sqlite3 ":memory:" ".read database/schema.sql" ".tables" "SELECT username FROM users;" "SELECT sku, stock_quantity FROM items;"
```

Expect `users`, `hubs`, `items`, `shipments`, `shipment_items` and
`tracking_events`, a user named `customer_alice`, and SKU `TECH-WM-001` with
quantity `120`. The database disappears when the command exits.

The script begins by dropping the existing tables, so re-running it against the same
file rebuilds seed data. Use a fresh database for this check. MySQL and
PostgreSQL execution has not been verified; CI and the backend use SQLite.

## Working together

Use a short-lived task branch from an up-to-date `main`, then open a pull request
back to `main`. Every PR needs review and approval from at least one other team
member. Follow the [contributing guide](docs/guides/CONTRIBUTING.md) for the complete process.

Keep responsibilities and scheduling information in the [project record](docs/PROJECT.md).
Its dates, presentation duration and Logbook expectations are provisional until
checked against the official course brief.
