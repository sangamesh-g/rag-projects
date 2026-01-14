🚀 uv – Modern Python Package Manager (Personal Notes)
What is uv?

uv is a modern, ultra-fast Python package manager written in Rust.

Think of it as an all-in-one replacement for:

pip + venv + pip-tools + poetry


But:

Faster

Simpler

More reproducible

Created by Astral (the team behind Ruff).

Why uv Exists (Problems It Solves)
Traditional Python Workflow
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip freeze > requirements.txt

Problems

❌ Slow package installs

❌ Dependency conflicts

❌ Hard-to-reproduce environments

❌ Too many tools for one job

What uv Fixes

⚡ Extremely fast installs

📦 Lockfiles by default

🧪 Automatic virtual environment handling

🔁 Reproducible builds

What uv Replaces
Old Tool	uv Replacement
pip	uv pip
virtualenv	uv venv
pip-tools	uv pip compile
poetry (basic use)	uv sync
🔥 Complete uv Cheat Sheet
1️⃣ Installation
Linux / macOS
curl -LsSf https://astral.sh/uv/install.sh | sh

Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

Verify Installation
**uv --version**

2️⃣ Create a Virtual Environment
**uv venv**


Creates:

.venv/

Activate (Optional)

Linux / macOS

source .venv/bin/activate


Windows

.venv\Scripts\activate


💡 You usually don’t need to activate manually if using uv run.

3️⃣ Install Packages (pip Replacement)
**uv pip install numpy pandas**


Install from file:

**uv pip install -r requirements.txt**


Editable install:

**uv pip install -e .**

4️⃣ Freeze Dependencies
**uv pip freeze**


Save to file:

**uv pip freeze > requirements.txt**

5️⃣ Lock Dependencies (IMPORTANT)
Compile Lockfile
**uv pip compile requirements.in -o requirements.lock**

Install Exactly from Lockfile
**uv pip sync requirements.lock**


🔑 Guarantees same dependency versions everywhere.

6️⃣ One-Command Project Setup (Best Feature)
uv sync creates (or updates) the virtual environment so it exactly matches the dependency spec and lockfile.
**uv sync**


What it does:

Creates virtual environment

Resolves dependencies

Installs packages

Uses lockfile if present

Equivalent to:

**venv + pip install + dependency resolution**

7️⃣ Run Python Without Activating venv 🔥
**uv run python app.py**


Run tools/scripts:
**
uv run pytest
uv run django-admin startproject mysite
**

Benefits:

Auto-uses .venv

Prevents global package pollution

8️⃣ Create a New Project
**
uv init my_project
cd my_project
uv sync
**

Creates:

pyproject.toml
.venv/

9️⃣ Add / Remove Dependencies (Poetry-like)

Add:

**uv add fastapi**


Remove:

**uv remove fastapi**


Apply changes:

**uv sync**

🔟 Python Version Management

Create venv with specific Python:

**uv venv --python 3.11**


Check Python version:

**uv run python --version**

1️⃣1️⃣ Upgrade Dependencies

Upgrade all:

**uv pip compile --upgrade requirements.in**


Upgrade a single package:

**uv pip compile --upgrade-package torch**

1️⃣2️⃣ Clear Cache (Rarely Needed)
**uv cache clean**

1️⃣3️⃣ pip vs uv
Feature	pip	uv
Speed	Slow	⚡ Very fast
Lockfile	❌	✅
Virtualenv	Manual	Automatic
Reproducibility	Weak	Strong
Modern workflow	❌	✅
1️⃣4️⃣ Recommended Project Structure
project/
├── pyproject.toml
├── requirements.in
├── requirements.lock
├── .venv/
└── app/

1️⃣5️⃣ How Professionals Use uv
RAG / ML / Backend
**uv init rag_project
uv add torch sentence-transformers faiss-cpu
uv run python ingest.py**

Django / FastAPI
**uv add django djangorestframework
uv run django-admin startproject app**

1️⃣6️⃣ Common Mistakes (Avoid These)

❌ Mixing pip and uv

❌ Installing packages globally

❌ Editing lockfiles manually

❌ Skipping uv sync

One-Line Summary

uv is a fast, modern Python package & environment manager that replaces pip + venv with a single tool.

Interview-Ready Answer

If asked “What is uv?”, say:

“uv is a Rust-based Python package manager that provides fast dependency resolution, lockfile-based reproducibility, and automatic virtual environment management.”

When You Should NOT Use uv

Avoid uv if:

You maintain legacy enterprise projects

Your organization mandates pip / poetry

You build PyPI libraries

Your team avoids tooling changes

You need maximum long-term stability

When uv IS a Very Good Choice

Use uv if:

You build applications (Django, FastAPI, RAG)

You want speed + reproducibility

You manage multiple projects

You like modern tooling

You care about clean environments
