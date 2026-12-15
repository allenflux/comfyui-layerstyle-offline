# LayerStyle

[简体中文](README.MD) · English

## About

Composite foreground and background layers with masks, then fine-tune color temperature, brightness, shadows, and highlights.

**Features**

- Set the blend mode and opacity for each layer
- Use a layer mask with optional inversion
- Adjust temperature, brightness, contrast, and saturation independently

<details>
<summary>Supported options for common parameters</summary>

- [LayerUtility: ImageBlend](docs-en/ports-11.md#node-110) · `blend_mode`  
  `normal` · `multply` · `screen` · `add` · `subtract` · `difference` · `darker` · `lighter` · `color_burn` · `color_dodge` · `linear_burn` · `linear_dodge` · `overlay` · `soft_light` · `hard_light` · `vivid_light` · `pin_light` · `linear_light` · `hard_mix`

</details>

<a name="catalog"></a>

[Browse all 171 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Match colors and composite two layers</summary>

1. Prepare foreground and background.
2. Match temperature and brightness.
3. Mask the foreground layer.
4. Composite and inspect the edges.

Nodes · [LayerColor: ColorTemperature](docs-en/ports-01.md#node-10) · [LayerColor: Brightness &amp; Contrast](docs-en/ports-01.md#node-4) · [LayerUtility: ImageBlend](docs-en/ports-11.md#node-110)

![Match colors and composite two layers (Chinese diagram)](docs-cn/art/workflow.svg)

![LayerColor: ColorTemperature wiring diagram](docs-cn/art/node-010.svg)

</details>

<details>
<summary>Invert all color channels</summary>

Invert all three channels of a solid `#4280D4` image in `RGB` mode.

Example node · [LayerColor: Negative](docs-en/ports-02.md#node-17)

![Invert all color channels](docs-cn/art/node-017.svg)

</details>

<details>
<summary>Blend two photos with a gradient mask</summary>

![Blend two photos with a gradient mask](image/create_gradient_mask_example.jpg)

</details>

<details>
<summary>Add a drop shadow to a product photo</summary>

![Add a drop shadow to a product photo](image/drop_shadow_example.jpg)

</details>

## ComfyUI workflow

[Invert all color channels · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/058-layer-negative.json)

The preview should measure `64 × 64` pixels.

[Blend two photos with a gradient mask · JSON](workflow/create_gradient_mask_example.json) · [Add a drop shadow to a product photo · JSON](workflow/drop_shadow_example.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-layerstyle-offline@2.0.47 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `LayerUtility: ImageBlend`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.MD#original)
