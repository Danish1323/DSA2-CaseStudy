"""
chart_generator.py — Generates clean, high-resolution PNG charts using Pillow (PIL).

No matplotlib needed! Produces publication-ready line and bar charts for the
analytical report and presentation slides.
"""

from PIL import Image, ImageDraw, ImageFont

PALETTE = {
    "Recursive DFS (Baseline)": (220, 53, 69),       # Red
    "Iterative DFS (Stack)": (13, 110, 253),         # Blue
    "Iterative BFS (Queue)": (25, 135, 84),          # Green
    "Scanline (Optimized)": (255, 140, 0),           # Orange
}


def _get_font(size=14):
    """Loads a clean TrueType font if available on macOS, otherwise falls back to default."""
    candidate_paths = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/SFNS.ttf",
        "/Library/Fonts/Arial.ttf",
    ]
    for path in candidate_paths:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def draw_line_chart(
    output_path,
    title,
    x_labels,
    series_dict,
    y_label,
    x_label="Grid Size (N x N)",
    width=1000,
    height=620,
):
    """
    Draws a multi-series line chart and saves it as a PNG image.
    series_dict: { series_name: [val_or_None_for_each_x] }
    """
    img = Image.new("RGB", (width, height), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    title_font = _get_font(22)
    axis_font = _get_font(15)
    tick_font = _get_font(13)
    legend_font = _get_font(14)

    margin_left = 95
    margin_right = 40
    margin_top = 80
    margin_bottom = 115

    plot_w = width - margin_left - margin_right
    plot_h = height - margin_top - margin_bottom

    # Title
    draw.text((margin_left, 22), title, fill=(20, 20, 20), font=title_font)

    # Collect numeric max y
    all_vals = [v for vals in series_dict.values() for v in vals if v is not None]
    max_y = max(all_vals) if all_vals else 1.0
    if max_y <= 0:
        max_y = 1.0
    max_y *= 1.12  # 12% headroom

    # Background grid & Y ticks
    num_ticks = 5
    for i in range(num_ticks + 1):
        frac = i / num_ticks
        y_px = int(margin_top + plot_h - frac * plot_h)
        y_val = max_y * frac
        draw.line([(margin_left, y_px), (margin_left + plot_w, y_px)], fill=(230, 230, 230), width=1)
        label = f"{y_val:.1f}" if max_y < 100 else f"{int(round(y_val)):,}"
        draw.text((12, y_px - 8), label, fill=(60, 60, 60), font=tick_font)

    # Axes
    draw.line([(margin_left, margin_top), (margin_left, margin_top + plot_h)], fill=(40, 40, 40), width=2)
    draw.line([(margin_left, margin_top + plot_h), (margin_left + plot_w, margin_top + plot_h)], fill=(40, 40, 40), width=2)

    # Axis labels
    draw.text((margin_left, margin_top - 26), y_label, fill=(40, 40, 40), font=axis_font)
    draw.text((margin_left + plot_w // 2 - 70, margin_top + plot_h + 42), x_label, fill=(40, 40, 40), font=axis_font)

    # X ticks
    n_x = len(x_labels)
    x_positions = []
    for idx, lbl in enumerate(x_labels):
        if n_x == 1:
            x_px = margin_left + plot_w // 2
        else:
            x_px = int(margin_left + (idx / (n_x - 1)) * plot_w)
        x_positions.append(x_px)
        draw.line([(x_px, margin_top + plot_h), (x_px, margin_top + plot_h + 6)], fill=(40, 40, 40), width=2)
        draw.text((x_px - 22, margin_top + plot_h + 12), lbl, fill=(50, 50, 50), font=tick_font)

    # Plot each series
    for name, vals in series_dict.items():
        color = PALETTE.get(name, (100, 100, 100))
        points = []
        for idx, val in enumerate(vals):
            if val is None:
                # Draw previous segment if broken
                if len(points) >= 2:
                    draw.line(points, fill=color, width=3)
                points = []
                continue
            x_px = x_positions[idx]
            y_px = int(margin_top + plot_h - (val / max_y) * plot_h)
            points.append((x_px, y_px))
            draw.ellipse([x_px - 5, y_px - 5, x_px + 5, y_px + 5], fill=color, outline=(255, 255, 255))
        if len(points) >= 2:
            draw.line(points, fill=color, width=3)

    # Legend at bottom
    lx = margin_left
    ly = height - 38
    for name in series_dict:
        color = PALETTE.get(name, (100, 100, 100))
        draw.rectangle([lx, ly, lx + 16, ly + 16], fill=color)
        draw.text((lx + 22, ly - 1), name, fill=(30, 30, 30), font=legend_font)
        lx += 225

    img.save(output_path)


def draw_grouped_bar_chart(
    output_path,
    title,
    categories,
    series_dict,
    y_label,
    width=1000,
    height=620,
):
    """
    Draws a grouped bar chart across scenarios and saves as PNG.
    """
    img = Image.new("RGB", (width, height), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    title_font = _get_font(22)
    axis_font = _get_font(15)
    tick_font = _get_font(13)
    legend_font = _get_font(14)

    margin_left = 95
    margin_right = 40
    margin_top = 80
    margin_bottom = 115

    plot_w = width - margin_left - margin_right
    plot_h = height - margin_top - margin_bottom

    draw.text((margin_left, 22), title, fill=(20, 20, 20), font=title_font)

    all_vals = [v for vals in series_dict.values() for v in vals if v is not None]
    max_y = max(all_vals) if all_vals else 1.0
    if max_y <= 0:
        max_y = 1.0
    max_y *= 1.15

    for i in range(6):
        frac = i / 5
        y_px = int(margin_top + plot_h - frac * plot_h)
        y_val = max_y * frac
        draw.line([(margin_left, y_px), (margin_left + plot_w, y_px)], fill=(230, 230, 230), width=1)
        label = f"{y_val:.1f}" if max_y < 100 else f"{int(round(y_val)):,}"
        draw.text((12, y_px - 8), label, fill=(60, 60, 60), font=tick_font)

    draw.line([(margin_left, margin_top), (margin_left, margin_top + plot_h)], fill=(40, 40, 40), width=2)
    draw.line([(margin_left, margin_top + plot_h), (margin_left + plot_w, margin_top + plot_h)], fill=(40, 40, 40), width=2)
    draw.text((margin_left, margin_top - 26), y_label, fill=(40, 40, 40), font=axis_font)

    n_cats = len(categories)
    series_names = list(series_dict.keys())
    n_series = len(series_names)
    group_w = plot_w / max(1, n_cats)
    bar_w = int((group_w * 0.72) / max(1, n_series))
    group_pad = (group_w - bar_w * n_series) / 2

    for c_idx, cat in enumerate(categories):
        gx = margin_left + c_idx * group_w
        draw.text((int(gx + group_w * 0.18), margin_top + plot_h + 14), cat, fill=(40, 40, 40), font=tick_font)
        for s_idx, s_name in enumerate(series_names):
            val = series_dict[s_name][c_idx]
            bx0 = int(gx + group_pad + s_idx * bar_w)
            bx1 = bx0 + bar_w - 3
            if val is None:
                draw.text((bx0 + 2, margin_top + plot_h - 18), "ERR", fill=(200, 40, 40), font=tick_font)
                continue
            bh = int((val / max_y) * plot_h)
            by0 = margin_top + plot_h - bh
            by1 = margin_top + plot_h
            color = PALETTE.get(s_name, (100, 100, 100))
            draw.rectangle([bx0, by0, bx1, by1], fill=color)

    lx = margin_left
    ly = height - 38
    for name in series_names:
        color = PALETTE.get(name, (100, 100, 100))
        draw.rectangle([lx, ly, lx + 16, ly + 16], fill=color)
        draw.text((lx + 22, ly - 1), name, fill=(30, 30, 30), font=legend_font)
        lx += 225

    img.save(output_path)
