"""Puts the toolkit on sys.path so runners can use prt.integrity."""
import sys

sys.path.insert(0, "../../toolkit")
from prt import integrity  # noqa: E402,F401
