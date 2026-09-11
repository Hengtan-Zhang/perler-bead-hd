# Perler Bead HD

Perler Bead HD is a skills-only Codex/ChatGPT plugin that converts user-owned or authorized fuse-bead chart images into exact solid-color pixel assets. The default formal output is a `104×104` RGB PNG, with a nearest-neighbor clean preview and an optional counting-grid preview.

拼豆图高清化插件：将用户拥有或获授权的拼豆图截图/照片重绘为精确尺寸的纯色像素图。默认输出 `104×104` PNG；每个像素格只有一种均匀颜色，不包含色号、圆孔或中心标记。

## Install in Codex

Add this repository as a plugin marketplace:

```powershell
codex plugin marketplace add ByteFoundryLab/perler-bead-hd
```
Restart the Codex/ChatGPT desktop app if prompted, open the plugin marketplace named **Perler Bead HD**, and install **perler-bead-hd**.

## Use

Attach a bead-chart image that you own or are authorized to transform, then ask:

```text
Use $perler-bead-hd to convert this image into a clean 104×104 bead pattern. Keep the visible subject unchanged, remove in-cell codes and bead holes, and make every pixel cell one uniform color.
```

自然语言也可以触发，例如：

```text
请把这张拼豆图高清化为 104×104，保持主体不变，去掉格内色号和圆孔，每格使用均匀纯色。
```

## Included

- Exact target-size solid-color PNG generation workflow.
- Deterministic `solidify_bead_grid.py` post-processing script.
- Nearest-neighbor clean and counting-grid previews.
- Synthetic dog, flower, and rocket fixtures for testing.
- No account connection, remote service, API key, or payment dependency.

## Rights and accuracy

- Process only images you own or are authorized to transform.
- Copyright, ownership, and attribution watermarks must not be removed or concealed.
- Exact manufacturer color codes and original bead counts are not claimed unless independently recovered and verified.
- The repository is public, but no open-source license is granted at this time.

## Repository layout

```text
.agents/plugins/marketplace.json
plugins/perler-bead-hd/
  .codex-plugin/plugin.json
  assets/
  skills/perler-bead-hd/
```
