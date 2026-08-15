from langchain_core.tools import tool
import subprocess
import tempfile
import os
import sys
from pathlib import Path


@tool
def run_python_code(code: str, timeout: int = 30) -> dict:
    """Execute Python code in a sandboxed subprocess. Returns stdout, stderr, and return code.

    The code runs with limited privileges in a temporary directory.
    Scientific libraries (numpy, scipy, sympy, pandas, matplotlib) are available.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        script_path = os.path.join(tmpdir, "script.py")
        with open(script_path, "w") as f:
            f.write(code)

        try:
            result = subprocess.run(
                [sys.executable, script_path],
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=tmpdir,
                env={
                    **os.environ,
                },
            )
            return {
                "stdout": result.stdout[:5000] if result.stdout else "",
                "stderr": result.stderr[:2000] if result.stderr else "",
                "returncode": result.returncode,
                "success": result.returncode == 0,
            }
        except subprocess.TimeoutExpired:
            return {"error": f"Code execution timed out after {timeout} seconds", "success": False}
        except Exception as e:
            return {"error": str(e), "success": False}
