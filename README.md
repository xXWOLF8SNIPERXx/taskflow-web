# TaskFlow Web

A Flask-based web task management application developed for the **Software Maintenance and Evolution** practical assignment (Weeks 1–8) at **Suez Canal University**. It combines structured Git/GitHub collaboration, automated unit and regression testing with PyTest, and a multi-stage GitHub Actions CI/CD pipeline.

---

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS
- **Testing:** PyTest (unit & regression testing)
- **Version Control & Collaboration:** Git, GitHub (branches, Issues, Pull Requests, code reviews)
- **CI/CD:** GitHub Actions

---

## Key Features

- Web interface for viewing and managing tasks
- Task deletion via a dedicated route (`/delete/<title>`)
- Separated service logic (`task_service.py`) and web layer (`app.py`)
- Automated unit and regression test suite (`test_tasks.py`)
- Structured maintenance documentation and bug-report workflow
- End-to-end automated **Test → Build → Deploy** pipeline on GitHub Actions

---

## Project Structure

```text
taskflow-web/
├── .github/
│   └── workflows/        # GitHub Actions CI/CD workflow (test, build, deploy)
├── app.py                # Flask entry point and web routes
├── task_service.py       # Core task management logic
├── test_tasks.py         # PyTest unit and regression tests
├── templates/            # HTML templates & CSS styling
└── docs/                 # Maintenance activities & bug report templates
```

---

## Routes

| Route | Description |
| :--- | :--- |
| `/` | Main index page for viewing and interacting with tasks |
| `/delete/<title>` | Deletes the task matching the given `<title>` |

---

## Getting Started

### Prerequisites

- Python 3
- `pip`
- Git

### Local Setup

1. Clone the repository:
   ```bash
   git clone [https://github.com/xXWOLF8SNIPERXx/taskflow-web.git](https://github.com/xXWOLF8SNIPERXx/taskflow-web.git)
   cd taskflow-web
   ```

2. Install dependencies:
   ```bash
   pip install flask pytest
   ```

3. Run the Flask development server:
   ```bash
   python app.py
   ```

4. Open the local server URL displayed in your terminal in a web browser.

---

## Running Tests

Run the automated PyTest suite locally before opening a Pull Request or pushing changes:

```bash
pytest
```

---

## CI/CD Pipeline

The repository uses a **GitHub Actions** workflow with three sequential jobs chained so broken code is blocked before reaching production:

1. **Test** — Runs the PyTest suite automatically on code changes to catch regressions and failing logic.
2. **Build** — Executes only if `test` passes, packages the project output, and transfers build artifacts to the next stage.
3. **Deploy** — Executes only if `build` succeeds, publishing updates automatically to the live deployment.

---

## Maintenance & Team Workflow

- **Branching & Commits:** Develop features and bug fixes on dedicated branches with descriptive commit messages, and resolve merge conflicts cleanly before integrating.
- **Issues & Reviews:** Track defects and tasks through GitHub Issues, open Pull Requests for review, and merge only after code review and passing CI checks.
- **Bug-Fix Cycle:** Document defects using the bug-report template, implement minimal targeted fixes, and add regression tests in `test_tasks.py` to prevent recurrence.

---

## Author

- **Mohamed Wael Mohamed Zaki** (`232000431`)
- **GitHub:** [@xXWOLF8SNIPERXx](https://github.com/xXWOLF8SNIPERXx)
- **Institution:** Suez Canal University — Software Engineering
