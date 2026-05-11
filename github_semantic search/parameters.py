"""
Global Parameters Configuration

This module centralizes all configuration parameters used across the RAG pipeline:
- Base paths and directories
- Repository settings
- Embedding configurations
- Model parameters
"""

import os

# ============================================
# Base Paths and Directory Configuration
# ============================================

BASE_PATH = "/content/drive/MyDrive/github_semantic_search_project"

# Subdirectories
REPOS_PATH = os.path.join(BASE_PATH, "repos")
DATA_PATH = os.path.join(BASE_PATH, "data")
EMBEDDINGS_PATH = os.path.join(BASE_PATH, "embeddings")
METADATA_PATH = os.path.join(BASE_PATH, "metadata")
INDEXES_PATH = os.path.join(BASE_PATH, "indexes")

# ============================================
# Repository Settings
# ============================================

REPO_NAME = "agentscope"
REPO_URL = "https://github.com/sangamesh-g/agentscope"

# ============================================
# Embedding and Model Settings
# ============================================

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 384

# ============================================
# Create All Required Directories
# ============================================

folders = [
    REPOS_PATH,
    DATA_PATH,
    EMBEDDINGS_PATH,
    METADATA_PATH,
    INDEXES_PATH
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

# ============================================
# Display Initialization Summary
# ============================================

print("\n" + "="*60)
print("✓ ALL PARAMETERS INITIALIZED SUCCESSFULLY!")
print("="*60)
print(f"\n📁 BASE_PATH: {BASE_PATH}")
print(f"📁 REPOS_PATH: {REPOS_PATH}")
print(f"📁 DATA_PATH: {DATA_PATH}")
print(f"📁 EMBEDDINGS_PATH: {EMBEDDINGS_PATH}")
print(f"📁 METADATA_PATH: {METADATA_PATH}")
print(f"📁 INDEXES_PATH: {INDEXES_PATH}")
print(f"\n🔗 REPO_NAME: {REPO_NAME}")
print(f"🔗 REPO_URL: {REPO_URL}")
print(f"\n🤖 EMBEDDING_MODEL: {EMBEDDING_MODEL}")
print(f"🤖 EMBEDDING_DIMENSION: {EMBEDDING_DIMENSION}")
print("="*60)
