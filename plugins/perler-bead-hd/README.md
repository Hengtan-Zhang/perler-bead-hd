# Perler Bead HD

Perler Bead HD converts user-owned or authorized fuse-bead chart screenshots and photos into clean, exact-size solid-color pixel assets. The default formal output is a `104×104` RGB PNG, accompanied by a nearest-neighbor preview and an optional counting-grid preview.

Source and installation instructions: https://github.com/ByteFoundryLab/perler-bead-hd

## Use it

Enable the plugin, attach a bead-chart image you own or are authorized to transform, and ask:

```text
Use $perler-bead-hd to convert this image into a clean 104×104 bead pattern. Keep the subject unchanged, remove in-cell codes and bead holes, and make every pixel cell one uniform color.
```

The skill can also be triggered naturally with requests such as “高清化这张拼豆图” or “turn this bead chart into a clean 80×80 pixel grid.”

## What it produces

- An exact target-size PNG, default `104×104`.
- A nearest-neighbor enlarged preview with no grid or cell marks.
- An optional counting-grid preview.

## Accuracy and rights

- The visible subject, pose, silhouette, and defining marks are identity-locked before redrawing.
- Each output pixel is one uniform bead color; no text, color code, hole, or center symbol is placed inside a cell.
- Exact manufacturer color codes and original bead counts are not claimed unless independently recovered and verified.
- The plugin does not remove copyright, ownership, or attribution watermarks. Supply an authorized clean source when such a mark overlaps the chart.
- No account connection, remote service, or credential is required by this skills-only plugin.
