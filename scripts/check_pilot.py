"""Check the written proposal and independently reproduce the illustrative economics."""
from pathlib import Path
import re
import math

root = Path(__file__).resolve().parents[1]
memo = root / "AI_Product_Investment_Memo.md"
documents = [memo] + [root / "reports" / (name + ".md") for name in (
    "executive_summary", "risk_register", "build_vs_buy", "prd_feature_spec", "ps_paragraph"
)]
for path in documents:
    body = path.read_text(encoding="utf-8")
    if not body.strip():
        raise ValueError(f"Empty document: {path}")
    for link in re.findall(r"\]\(([^)]+)\)", body):
        if not (path.parent / link).is_file():
            raise FileNotFoundError(link)
text = memo.read_text(encoding="utf-8")
assert re.findall(r"^## (\d+)\.", text, re.M) == list("1234567")
assert len(re.findall(r"[.!?](?:\s|$)", text.split("## 7.")[-1])) == 3
words = len(documents[-1].read_text(encoding="utf-8").split("\n", 1)[1].split())
assert words == 150, words
print("Documents: 6 | Sections: 7 | PS words:", words)
for volume, share, minutes, expected in [
    (10000, .6, 1, -12000), (10000, .6, 2, 0), (10000, .6, 3, 12000),
    (10000, .4, 2, -8000), (5000, .6, 2, -10000)
]:
    cost = 18000 + volume * .4 + 200 * 5 / 60 * 120
    value = volume * minutes / 60 * 120 * share
    net = value - cost
    assert math.isclose(net, expected, abs_tol=.001)
    threshold = cost * 60 / (volume * 120 * share)
    print(f"N={volume} reuse={share:.0%} minutes={minutes} net={net:.0f} "
          f"ROI={net/cost:.1%} break-even={threshold:.2f}")
print("Proposal checks passed. Dashboard behavior requires a separate check.")
