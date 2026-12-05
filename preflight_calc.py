#!/usr/bin/env python3
"""Deterministic commercial print preflight calculator (bleed, trim, safety box, DPI, spine width)."""
import argparse
import json

def compute_preflight(width_in: float, height_in: float, bleed_in: float = 0.125, safe_in: float = 0.125, dpi: int = 300, pages: int = 0, ppi: float = 400.0):
    full_w = round(width_in + 2 * bleed_in, 4)
    full_h = round(height_in + 2 * bleed_in, 4)
    safe_w = round(max(0.0, width_in - 2 * safe_in), 4)
    safe_h = round(max(0.0, height_in - 2 * safe_in), 4)
    px_w = round(full_w * dpi)
    px_h = round(full_h * dpi)
    spine_in = round((pages / 2.0) / ppi, 4) if pages and ppi > 0 else 0.0
    return {
        "trim_size_in": [width_in, height_in],
        "bleed_in": bleed_in,
        "document_size_with_bleed_in": [full_w, full_h],
        "safe_live_area_in": [safe_w, safe_h],
        "target_dpi": dpi,
        "pixel_dimensions_at_dpi": [px_w, px_h],
        "spine_width_in": spine_in,
        "press_ready": dpi >= 300 and bleed_in >= 0.125,
    }

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Bozail Commercial Print Preflight Calculator")
    p.add_argument("--width", type=float, default=8.5)
    p.add_argument("--height", type=float, default=11.0)
    p.add_argument("--bleed", type=float, default=0.125)
    p.add_argument("--safe", type=float, default=0.125)
    p.add_argument("--dpi", type=int, default=300)
    p.add_argument("--pages", type=int, default=0)
    p.add_argument("--ppi", type=float, default=400.0)
    a = p.parse_args()
    print(json.dumps(compute_preflight(a.width, a.height, a.bleed, a.safe, a.dpi, a.pages, a.ppi), indent=2))
