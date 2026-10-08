"""Repository edition of Tamerlan Omralinov's S6E8 Kaggle notebook.

Run with: python scripts/train.py --data-dir data --output-dir outputs
Training executes the notebook's code cells in their original order.
"""
import argparse
import json
import os
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", required=True, type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    parser.add_argument("--quick", action="store_true", help="3 folds, 16 epochs")
    parser.add_argument("--folds", type=int, help="Override the default fold count")
    parser.add_argument("--no-gbdt", action="store_true", help="Train only the neural model")
    parser.add_argument("--proof", action="store_true", help="Re-run the residual diagnostic")
    args = parser.parse_args()
    if args.folds is not None and args.folds < 2:
        parser.error("--folds must be at least 2")
    for name in ("train.csv", "test.csv"):
        if not (args.data_dir / name).is_file():
            parser.error(f"Missing {args.data_dir / name}")
    os.environ["S6E8_DATA_DIR"] = str(args.data_dir.resolve())
    os.environ["S6E8_OUTPUT_DIR"] = str(args.output_dir.resolve())
    os.environ["S6E8_QUICK"] = str(int(args.quick))
    os.environ["S6E8_RUN_GBDT"] = str(int(not args.no_gbdt))
    os.environ["S6E8_RUN_PROOF"] = str(int(args.proof))
    if args.folds is not None:
        os.environ["S6E8_FOLDS"] = str(args.folds)
    notebook = Path(__file__).resolve().parents[1] / "notebooks" / "lookup_transformer.ipynb"
    cells = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
    namespace = {"__name__": "__main__"}
    for i, cell in enumerate(cells):
        if cell["cell_type"] == "code":
            source = cell["source"]
            if isinstance(source, list):
                source = "".join(source)
            exec(compile(source, f"{notebook}:cell-{i}", "exec"), namespace)


if __name__ == "__main__":
    main()

