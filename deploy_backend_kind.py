from __future__ import annotations

import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BACKEND_DIR = ROOT / "backend"
K8S_DIR = ROOT / "k8s"
IMAGE_NAME = "devops-backend:v1"
KIND_CLUSTER_NAME = "devops-copilot"


def run_command(command: list[str], cwd: Path) -> None:
    print(f"Running: {' '.join(command)} (cwd={cwd})")
    subprocess.run(command, cwd=cwd, check=True)


def main() -> None:
    run_command(["docker", "build", "-t", IMAGE_NAME, "."], BACKEND_DIR)
    run_command(["kind", "load", "docker-image", IMAGE_NAME, "--name", KIND_CLUSTER_NAME], ROOT)
    run_command(["kubectl", "delete", "all", "--all"], K8S_DIR)
    run_command(["kubectl", "apply", "-f", "."], K8S_DIR)
    run_command(["kubectl", "get", "pods"], K8S_DIR)



if __name__ == "__main__":
    main()