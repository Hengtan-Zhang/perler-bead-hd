from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageStat


def sample_logical_cells(source: Image.Image, count: int, palette_colors: int) -> Image.Image:
    xs = [round(index * source.width / count) for index in range(count + 1)]
    ys = [round(index * source.height / count) for index in range(count + 1)]
    cells = Image.new("RGB", (count, count), "white")

    for row in range(count):
        for column in range(count):
            left, right = xs[column], xs[column + 1]
            top, bottom = ys[row], ys[row + 1]
            cell_width = max(1, right - left)
            cell_height = max(1, bottom - top)
            margin_x = max(1, cell_width // 6)
            margin_y = max(1, cell_height // 6)
            inner = source.crop(
                (
                    min(right - 1, left + margin_x),
                    min(bottom - 1, top + margin_y),
                    max(left + margin_x + 1, right - margin_x),
                    max(top + margin_y + 1, bottom - margin_y),
                )
            )
            color = tuple(int(round(value)) for value in ImageStat.Stat(inner).median)
            if min(color) >= 240:
                color = (255, 255, 255)
            elif max(color) - min(color) <= 12 and sum(color) / 3 >= 200:
                color = (255, 255, 255)
            cells.putpixel((column, row), color)

    return cells.quantize(
        colors=min(palette_colors, 256),
        method=Image.Quantize.MEDIANCUT,
        dither=Image.Dither.NONE,
    ).convert("RGB")


def make_grid_preview(grid: Image.Image, scale: int) -> Image.Image:
    width = grid.width * scale
    height = grid.height * scale
    preview = grid.resize((width, height), Image.Resampling.NEAREST)
    draw = ImageDraw.Draw(preview)

    for index in range(grid.width + 1):
        coordinate = min(index * scale, width - 1)
        major = index % 10 == 0
        draw.line(
            (coordinate, 0, coordinate, height - 1),
            fill=(82, 82, 82) if major else (174, 174, 174),
            width=2 if major else 1,
        )
    for index in range(grid.height + 1):
        coordinate = min(index * scale, height - 1)
        major = index % 10 == 0
        draw.line(
            (0, coordinate, width - 1, coordinate),
            fill=(82, 82, 82) if major else (174, 174, 174),
            width=2 if major else 1,
        )
    return preview


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert a clean bead-grid render into exact solid-color pixel assets."
    )
    parser.add_argument("source", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--source-grid", type=int, required=True)
    parser.add_argument("--target-grid", type=int, default=104)
    parser.add_argument("--preview-scale", type=int, default=10)
    parser.add_argument("--palette-colors", type=int, default=64)
    parser.add_argument("--stem", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.source_grid <= 0 or args.target_grid <= 0 or args.preview_scale <= 0:
        raise ValueError("Grid sizes and preview scale must be positive")
    if args.source_grid > args.target_grid:
        raise ValueError(
            f"Source grid {args.source_grid} exceeds target grid {args.target_grid}; "
            "choose a larger target or resize intentionally before solidifying."
        )

    source = Image.open(args.source).convert("RGB")
    cells = sample_logical_cells(source, args.source_grid, args.palette_colors)
    grid = Image.new("RGB", (args.target_grid, args.target_grid), "white")
    offset = (
        (args.target_grid - cells.width) // 2,
        (args.target_grid - cells.height) // 2,
    )
    grid.paste(cells, offset)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    exact = args.output_dir / f"{args.stem}.png"
    clean_preview = args.output_dir / f"{args.stem}-preview.png"
    grid_preview = args.output_dir / f"{args.stem}-grid-preview.png"

    grid.save(exact, format="PNG", optimize=True)
    grid.resize(
        (
            args.target_grid * args.preview_scale,
            args.target_grid * args.preview_scale,
        ),
        Image.Resampling.NEAREST,
    ).save(clean_preview, format="PNG", optimize=True)
    make_grid_preview(grid, args.preview_scale).save(
        grid_preview, format="PNG", optimize=True
    )

    with Image.open(exact) as check:
        if check.size != (args.target_grid, args.target_grid):
            raise RuntimeError(f"Unexpected exact output size: {check.size}")

    print(f"source_grid={cells.width}x{cells.height}")
    print(f"exact={exact} size={grid.size}")
    print(f"clean_preview={clean_preview}")
    print(f"grid_preview={grid_preview}")


if __name__ == "__main__":
    main()
