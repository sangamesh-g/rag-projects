What is uv?

uv is a modern, ultra-fast Python package manager written in Rust.

Think of it as:

pip + venv + pip-tools + poetry (but faster and simpler)

It was created by Astral (the team behind Ruff).

Why uv Exists (The Problem It Solves)

Traditional Python workflow is:

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip freeze > requirements.txt


Problems:

Slow installs

Dependency conflicts

Hard to reproduce environments

Multiple tools needed

uv fixes this with:

⚡ Extremely fast installs

📦 Lockfiles by default

🧪 Automatic virtualenv handling

🔁 Reproducible builds

What uv Replaces
Old Tool	uv Replacement
pip	uv pip
virtualenv	uv venv
pip-tools	uv pip compile
poetry (basic use)	uv sync
🔥 COMPLETE uv CHEAT SHEET
1️⃣ Installation
Linux / macOS
curl -LsSf https://astral.sh/uv/install.sh | sh

Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"


Verify:

uv --version

2️⃣ Create a Virtual Environment
uv venv


Creates:

.venv/


Activate:

Linux / macOS

source .venv/bin/activate


Windows

.venv\Scripts\activate


👉 You usually don’t need to activate manually if using uv run.

3️⃣ Install Packages (pip replacement)
uv pip install numpy pandas


Install from file:

uv pip install -r requirements.txt


Editable install:

uv pip install -e .

4️⃣ Freeze Dependencies
uv pip freeze


Save:

uv pip freeze > requirements.txt

5️⃣ Lock Dependencies (IMPORTANT)
Compile a lockfile
uv pip compile requirements.in -o requirements.lock


Install exactly from lockfile:

uv pip sync requirements.lock


🔑 This guarantees same versions everywhere.

6️⃣ One-Command Project Setup (Best Feature)
uv sync


What this does:

Creates virtualenv

Installs all dependencies

Uses lockfile if present

Equivalent to:

venv + pip install + dependency resolution

7️⃣ Run Python Without Activating venv (🔥)
uv run python app.py


Run scripts:

uv run pytest
uv run django-admin startproject mysite


This:

Auto-uses .venv

Prevents global pollution

8️⃣ Create a New Project
uv init my_project
cd my_project
uv sync


Creates:

pyproject.toml
.venv/

9️⃣ Add / Remove Dependencies (Poetry-like)

Add:

uv add fastapi


Remove:

uv remove fastapi


Update:

uv sync

🔟 Python Version Management

Use specific Python:

uv venv --python 3.11


Check Python:

uv run python --version

11️⃣ Upgrade Dependencies

Upgrade all:

uv pip compile --upgrade requirements.in


Upgrade one package:

uv pip compile --upgrade-package torch

12️⃣ Clear Cache (Rarely Needed)
uv cache clean

13️⃣ Compare pip vs uv
Feature	pip	uv
Speed	Slow	⚡ Very fast
Lockfile	❌	✅
Virtualenv	Manual	Automatic
Reproducible	Weak	Strong
Modern workflow	❌	✅
14️⃣ Recommended Project Structure (Best Practice)
project/
├── pyproject.toml
├── requirements.in
├── requirements.lock
├── .venv/
└── app/

15️⃣ How Professionals Use uv
For RAG / ML / Backend:
uv init rag_project
uv add torch sentence-transformers faiss-cpu
uv run python ingest.py

For Django / FastAPI:
uv add django djangorestframework
uv run django-admin startproject app

16️⃣ Common Mistakes (Avoid These)

❌ Mixing pip and uv
❌ Installing globally
❌ Editing lockfile manually
❌ Ignoring uv sync

One-Line Summary (Memorize This)

uv is a fast, modern Python package & environment manager that replaces pip + venv with one tool.

Interview-Ready Answer

If asked:

“What is uv?”

Say:

“uv is a Rust-based Python package manager that provides fast dependency resolution, lockfile-based reproducibility, and automatic virtual environment management.”



When You Should NOT Use uv

Avoid uv if:

You’re maintaining a legacy enterprise project

Your org mandates pip / poetry

You’re building PyPI libraries

Your team hates tool changes

You need maximum long-term stability

When uv IS a Very Good Choice

Use uv if:

You’re building apps (Django, FastAPI, RAG)

You want speed + reproducibility

You manage multiple projects

You’re comfortable with modern tooling

You care about clean environments
