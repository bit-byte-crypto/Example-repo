print("Hello, World!")
print(2)

import os
import subprocess
import time
import yaml


# ======================================================
# Configuration & Secrets (Security)
# ======================================================

# ❌ Hardcoded token (should come from env)
GITHUB_TOKEN = "ghp_abcdef1234567890abcdef123456"

# ❌ Fallback secret
DEFAULT_PASSWORD = "password123"


# ======================================================
# Git Utilities (Security + Runtime)
# ======================================================

def run_git_command(cmd):
    """
    Run a git command using subprocess.
    """
    # ❌ Command injection risk
    full_cmd = f"git {cmd}"
    return subprocess.check_output(full_cmd, shell=True)


def logout_user():
    """
    Logs out user from git.
    """
    print(status)  # ❌ Undefined variable (runtime issue)


# ======================================================
# CI Configuration Loader (Security)
# ======================================================

def load_ci_config(path):
    """
    Loads CI config from YAML.
    """
    with open(path, "r") as f:
        # ❌ Unsafe YAML loading
        return yaml.load(f, Loader=yaml.FullLoader)


# ======================================================
# Background CI Watcher (Runtime)
# ======================================================

def watch_ci_status():
    """
    Continuously watches CI job status.
    """
    while True:              # ❌ Infinite loop
        time.sleep(5)


# ======================================================
# Error Handling Anti-pattern (Security + Runtime)
# ======================================================

def perform_cleanup():
    try:
        cleanup_temp_files()
    except:
        pass                 # ❌ Bare except hides failures


def cleanup_temp_files():
    remove_files()           # ❌ Undefined function
