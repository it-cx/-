"""
Design Image Analyzer - Uses Claude Vision API to analyze UI design images
and generate structured descriptions for prototype generation.

Usage:
  set ANTHROPIC_API_KEY=your_key_here
  python analyze_designs.py
"""

import anthropic
import base64
import json
import os
import sys
from pathlib import Path

# === CONFIG ===
DESIGN_DIR = r"D:\ChromeDownload\普西尼"
OUTPUT_FILE = r"E:\ZCode\PMassistant\design_source\design_analysis.json"
API_KEY = os.environ.get("ANTHROPIC_API_KEY")

if not API_KEY:
    print("ERROR: Set ANTHROPIC_API_KEY environment variable")
    print("  set ANTHROPIC_API_KEY=sk-ant-...")
    sys.exit(1)

client = anthropic.Anthropic(api_key=API_KEY)

PROMPT = """You are a UI/UX expert analyzing a mobile app design screenshot.
Describe this screen in precise detail so a frontend developer can recreate it pixel-perfect.

Return a JSON object:
{
  "page_name": "inferred page name",
  "type": "home|list|detail|form|cart|profile|coupon|order|modal|merchant|other",
  "layout": "description of overall layout structure",
  "sections": [
    {
      "name": "section name (e.g. header, banner, icon-grid, product-list, bottom-nav)",
      "y_position": "top|middle|bottom",
      "components": [
        {
          "type": "text|image|button|input|card|icon|badge|divider|grid",
          "content": "what it says or shows",
          "style": "color, size, weight, etc.",
          "position": "where in the section"
        }
      ]
    }
  ],
  "colors": {
    "background": "#hex",
    "primary": "#hex",
    "accent": "#hex",
    "text_primary": "#hex",
    "text_secondary": "#hex",
    "card_bg": "#hex"
  },
  "typography": {
    "title_size": "px",
    "body_size": "px",
    "caption_size": "px"
  },
  "navigation": "tab_bar|back_button|none|modal_close",
  "interactions": ["list of interactive elements and their likely actions"]
}

Be specific about:
- Exact text content (Chinese characters)
- Color values
- Component sizes and positions
- Spacing and padding patterns
- Whether this is a full page or a modal/overlay
- What tab is currently active (if bottom nav is visible)
"""


def analyze_image(image_path: str) -> dict:
    """Send image to Claude API for analysis."""
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    # Detect media type
    ext = Path(image_path).suffix.lower()
    media_type = "image/png" if ext == ".png" else "image/jpeg"

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2048,
        system="You are a UI/UX design analyzer. Always respond with valid JSON only.",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": image_data,
                        },
                    },
                    {"type": "text", "text": PROMPT},
                ],
            }
        ],
    )

    # Parse JSON from response
    text = response.content[0].text
    # Handle possible markdown wrapping
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0]
    elif "```" in text:
        text = text.split("```")[1].split("```")[0]
    return json.loads(text)


def main():
    design_dir = Path(DESIGN_DIR)
    if not design_dir.exists():
        print(f"ERROR: Directory not found: {design_dir}")
        sys.exit(1)

    png_files = sorted(design_dir.glob("*.png"))
    print(f"Found {len(png_files)} design images\n")

    results = {}
    for i, png_path in enumerate(png_files):
        name = png_path.name
        print(f"[{i+1}/{len(png_files)}] Analyzing: {name} ...", end=" ", flush=True)
        try:
            analysis = analyze_image(str(png_path))
            results[name] = analysis
            page_type = analysis.get("type", "?")
            print(f"OK ({page_type})")
        except Exception as e:
            print(f"FAILED: {e}")
            results[name] = {"error": str(e)}

    # Save results
    output_path = Path(OUTPUT_FILE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\nDone! Analysis saved to: {output_path}")
    print(f"Success: {sum(1 for v in results.values() if 'error' not in v)}/{len(results)}")


if __name__ == "__main__":
    main()
