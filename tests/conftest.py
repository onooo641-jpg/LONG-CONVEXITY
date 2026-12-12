"""Test-wide settings."""
import os

# The live bot pushes its journal to the repo after a session (bridge/journal_upload.py). Tests must never push;
# tests/test_journal_upload.py turns it back on against a throwaway local remote.
os.environ["BRIDGE_JOURNAL_PUSH"] = "0"
