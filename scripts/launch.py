"""Run the sealed runner and keep a gzip receipt: python scripts/launch.py <run_dir_name>."""
import os
import sys

from prt_path import integrity

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
name = sys.argv[1]
receipt = os.path.join(PKG, "results/receipts", f"{name}.json.gz")
r = integrity.run_with_receipt([sys.executable, os.path.join(HERE, "run_extension.py"), name], receipt, cwd=PKG, timeout=1800)
sys.stdout.write(r["stdout"])
sys.stderr.write(r["stderr"])
sys.exit(r["returncode"] if r["returncode"] is not None else 1)
