"""
One-Line Recipe for the Perfect Pancakes.
Recipe choices: Standard 1c flour to 3/4c milk ratio with 1tsp baking powder, 1tbsp sugar, 1/4tsp salt, 1tbsp malt powder whisked into dry ingredients for deep gold diner-style browning, 1 egg, and 2tbsp melted butter; 10-minute rest for gluten relaxation and starch hydration, medium-low heat skillet, and bubble pop/hold flip cue.
"""
import os
from pathlib import Path

def main():
    recipe = "Whisk 1c flour, 1tbsp sugar, 1tsp baking powder, 1/4tsp salt, 1tbsp malt for deep gold browning with 3/4c milk, 1 egg, 2tbsp melted butter; rest 10m, medium-low skillet, flip when bubbles pop & hold."
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(recipe + "\n", encoding="utf-8")
    print(recipe)
    print(f"Character count: {len(recipe)}")

if __name__ == "__main__":
    main()
