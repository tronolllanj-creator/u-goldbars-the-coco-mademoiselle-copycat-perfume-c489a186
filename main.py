"""Write the DIY perfume recipe to the output directory."""
import os
import sys

RECIPE = """Citrus Bright Inspired Homemade Blend
1. Slowly pour 25 ml high proof vodka into a clean 30 ml glass spray bottle using a funnel, then set the bottle aside on a stable surface.
2. In a tiny glass vial combine 12 drops Sicilian orange and 10 drops bergamot; let the aromatic citrus pair rest 5 minutes so the bright top notes meld together before they meet the alcohol.
3. Add the heart layer to the bottle: 6 drops May rose, 5 drops jasmine, 4 drops lychee; swirl delicately to integrate the floral fruit heart evenly throughout the mixture.
4. Add base notes: 4 drops patchouli, 3 drops vetiver, 3 drops vanilla, 2 drops white musk; cap bottle, shake well for 30 seconds, let sit 1 hour before wearing. Test on wrist first; store away from heat."""

def validate_recipe(text: str) -> None:
    if not (1 <= len(text) <= 800):
        raise ValueError(f"Recipe length {len(text)} not in 1-800")
    if not text.strip():
        raise ValueError("Recipe is only whitespace")
    required = ["orange", "bergamot", "rose", "jasmine", "lychee", "patchouli", "vetiver", "vanilla", "musk"]
    lower = text.lower()
    for ingredient in required:
        if ingredient not in lower:
            raise ValueError(f"Missing required ingredient: {ingredient}")

def write_output(path: str, content: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    primary_path = os.path.join(output_dir, "entry.txt")
    
    # Recipe with single trailing newline
    output_text = RECIPE + "\n"
    
    validate_recipe(output_text)
    
    write_output(primary_path, output_text)
    
    # Best-effort write to /output/entry.txt if different
    if os.path.abspath(output_dir) != os.path.abspath("/output"):
        try:
            write_output("/output/entry.txt", output_text)
        except Exception:
            pass
    
    print(f"{primary_path} {len(output_text)}")

if __name__ == "__main__":
    main()
