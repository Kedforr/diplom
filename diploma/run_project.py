from __future__ import annotations

import json
import os
from pathlib import Path


os.environ.setdefault("MPLBACKEND", "Agg")


def main() -> None:
    notebook_path = Path("main_notebook.ipynb")
    if not notebook_path.exists():
        raise FileNotFoundError("Run this script from the project root containing main_notebook.ipynb")

    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    namespace = {
        "__name__": "__main__",
        "display": lambda *args, **kwargs: None,
    }

    for index, cell in enumerate(notebook["cells"]):
        if cell.get("cell_type") != "code":
            continue
        print(f"Running notebook code cell {index}...")
        source = "".join(cell.get("source", []))
        exec(compile(source, f"main_notebook.ipynb:cell{index}", "exec"), namespace)

    print("\nDone. Updated results are in the results/ directory.")


if __name__ == "__main__":
    main()
