"""Fast checks without competition data or full training."""
import ast
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for path in ROOT.rglob("*.py"):
    if ".venv" not in path.parts:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
for path in (ROOT / "notebooks").glob("*.ipynb"):
    nb = json.loads(path.read_text(encoding="utf-8"))
    assert nb["nbformat"] == 4
    for i, cell in enumerate(nb["cells"]):
        if cell["cell_type"] == "code":
            source = cell["source"]
            ast.parse("".join(source) if isinstance(source, list) else source, filename=f"{path}:cell-{i}")

sys.path.insert(0, str(ROOT / "src"))
import torch
from lookup_transformer import LookupTransformer

torch.manual_seed(42)
model = LookupTransformer(totv=18, ncat=3, nder=2, d=16, k=4, layers=1, heads=2, drop=0.0)
# Offsets 0, 6, 12; local index zero represents a missing value.
ids = torch.tensor([[0, 6, 12], [1, 8, 15], [5, 11, 17]])
cn, dn = torch.randn(3, 3), torch.randn(3, 2)
cm, dm = torch.zeros_like(cn), torch.zeros_like(dn)
cm[0] = 1
dm[0] = 1
logits = model(ids, cn, cm, dn, dm)
assert logits.shape == (3,) and torch.isfinite(logits).all()
# Masked numeric values must have no effect on their corresponding tokens.
changed = cn.clone()
changed[0] += 100
assert torch.allclose(logits, model(ids, changed, cm, dn, dm))
torch.nn.functional.binary_cross_entropy_with_logits(logits, torch.tensor([0., 1., 0.])).backward()
assert model.emb.weight.grad is not None
assert torch.isfinite(model.emb.weight.grad).all()
assert model.emb.weight.grad[0].abs().sum() > 0
print("Validated Python and notebook syntax; model forward, missingness, and gradients.")

