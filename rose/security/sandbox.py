"""Sandboxing utilities for isolating risky tool execution.

Provides a thin abstraction that can run commands either via a plain
subprocess (default, used in local/dev environments) or inside a Docker
container when stronger isolation is required and Docker is available.
"""

import shutil
import subprocess
import sys
from dataclasses import dataclass
from typing import Optional


@dataclass
class SandboxResult:
    stdout: str
    stderr: str
    returncode: int
    success: bool
    timed_out: bool = False


class Sandbox:
    """Runs code/commands in an isolated subprocess, optionally inside Docker."""

    def __init__(self, use_docker: bool = False, docker_image: str = "python:3.12-slim"):
        self.use_docker = use_docker and shutil.which("docker") is not None
        self.docker_image = docker_image

    def run_python(self, code: str, timeout: int = 30) -> SandboxResult:
        if self.use_docker:
            return self._run_in_docker(["python", "-c", code], timeout)
        return self._run_subprocess([sys.executable, "-c", code], timeout)

    def run_command(self, command: list[str], timeout: int = 30) -> SandboxResult:
        if self.use_docker:
            return self._run_in_docker(command, timeout)
        return self._run_subprocess(command, timeout)

    def _run_subprocess(self, command: list[str], timeout: int) -> SandboxResult:
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            return SandboxResult(
                stdout=result.stdout,
                stderr=result.stderr,
                returncode=result.returncode,
                success=result.returncode == 0,
            )
        except subprocess.TimeoutExpired:
            return SandboxResult(stdout="", stderr="Execution timed out", returncode=-1, success=False, timed_out=True)
        except Exception as e:
            return SandboxResult(stdout="", stderr=str(e), returncode=-1, success=False)

    def _run_in_docker(self, command: list[str], timeout: int) -> SandboxResult:
        docker_command = [
            "docker", "run", "--rm",
            "--network", "none",
            "--memory", "256m",
            "--cpus", "1",
            self.docker_image,
            *command,
        ]
        return self._run_subprocess(docker_command, timeout)
