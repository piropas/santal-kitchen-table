from pathlib import Path

RECIPE = """Cedar Shavings & Suede | Santal 33-inspired, 100 g
Weigh on a 0.1 g scale: 90.0 g perfumer's alcohol, 4.0 g sandalwood oil (Santalum album), 1.5 g Virginia cedarwood oil, 1.5 g Ambroxan (10% in perfumer's alcohol), 0.3 g cardamom oil, 0.8 g iris accord, 0.5 g violet accord, 0.7 g soft leather accord and 0.7 g papyrus accord. Buy ethanol-soluble fine-fragrance accords and check the suppliers' IFRA Category 4 limits for the finished blend, including shared restricted ingredients.
Tare a clean, dry glass bottle. Weigh in the scent materials, add the alcohol, cap and gently swirl until uniform. Label and date it. Macerate sealed for 21 days in a cool, dark cupboard. Keep away from heat and flames.
Patch-test the cured perfume on a small area of intact skin before wider use. Stop if irritation develops."""

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")
