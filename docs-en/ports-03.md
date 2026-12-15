# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: Name To Color](#node-21) | `LayerUtility: NameToColor` | 7 / 1 | `IMAGE` · `STRING` |
| [LayerFilter: Add Grain](#node-22) | `LayerFilter: AddGrain` | 4 / 0 | `IMAGE` |
| [LayerFilter: ChannelShake](#node-23) | `LayerFilter: ChannelShake` | 4 / 0 | `IMAGE` |
| [LayerFilter: ColorMap](#node-24) | `LayerFilter: ColorMap` | 3 / 0 | `IMAGE` |
| [LayerFilter: Distort Displace](#node-25) | `LayerFilter: DistortDisplace` | 9 / 1 | `IMAGE` |
| [LayerFilter: Film](#node-26) | `LayerFilter: Film` | 13 / 1 | `IMAGE` |
| [LayerFilter: Film V2](#node-27) | `LayerFilter: FilmV2` | 14 / 1 | `IMAGE` |
| [LayerFilter: Gaussian Blur V2](#node-28) | `LayerFilter: GaussianBlurV2` | 2 / 0 | `IMAGE` |
| [LayerFilter: GaussianBlur](#node-29) | `LayerFilter: GaussianBlur` | 2 / 0 | `IMAGE` |
| [LayerFilter: HalfTone](#node-30) | `LayerFilter: HalfTone` | 7 / 1 | `IMAGE` |

<a name="node-21"></a>

### LayerUtility: Name To Color

Workflow ID `LayerUtility: NameToColor` · Menu `😺dzNodes/LayerColor`

![LayerUtility: Name To Color · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color_name` | `STRING` | Text |
| Required | `palette` | `COMBO` | Dropdown |
| Required | `in_palette_only` | `BOOLEAN` | Boolean |
| Required | `default_color` | `STRING` | Text |
| Required | `size` | `COMBO` | Dropdown |
| Required | `custom_width` | `INT` | 4 to 99999 |
| Required | `custom_height` | `INT` | 4 to 99999 |
| Optional | `size_as` | `*` | Wildcard |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `color` | `STRING` | Text |

<a name="node-22"></a>

### LayerFilter: Add Grain

Workflow ID `LayerFilter: AddGrain` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: Add Grain · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `grain_power` | `FLOAT` | 0 to 1 |
| Required | `grain_scale` | `FLOAT` | 0.1 to 10 |
| Required | `grain_sat` | `FLOAT` | 0 to 1 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-23"></a>

### LayerFilter: ChannelShake

Workflow ID `LayerFilter: ChannelShake` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: ChannelShake · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `distance` | `INT` | 1 to 999 |
| Required | `angle` | `FLOAT` | -360 to 360 |
| Required | `mode` | `COMBO` | `RGB` / `RBG` / `BGR` / `BRG` / `GBR` / `GRB` |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-24"></a>

### LayerFilter: ColorMap

Workflow ID `LayerFilter: ColorMap` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: ColorMap · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `color_map` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-25"></a>

### LayerFilter: Distort Displace

Workflow ID `LayerFilter: DistortDisplace` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: Distort Displace · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `material_image` | `IMAGE` | Image batch |
| Required | `distort_strength` | `FLOAT` | -999 to 999 |
| Required | `smoothness` | `INT` | 0 to 99 |
| Required | `anti_aliasing` | `INT` | 1 to 16 |
| Required | `shadow_blend_mode` | `COMBO` | Dropdown |
| Required | `shadow_strength` | `INT` | 0 to 100 |
| Required | `highlight_blend_mode` | `COMBO` | Dropdown |
| Required | `highlight_strength` | `INT` | 0 to 100 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `displaced_material` | `IMAGE` | Image batch |

<a name="node-26"></a>

### LayerFilter: Film

Workflow ID `LayerFilter: Film` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: Film · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `center_x` | `FLOAT` | 0 to 1 |
| Required | `center_y` | `FLOAT` | 0 to 1 |
| Required | `saturation` | `FLOAT` | 0.01 to 3 |
| Required | `vignette_intensity` | `FLOAT` | 0 to 1 |
| Required | `grain_power` | `FLOAT` | 0 to 1 |
| Required | `grain_scale` | `FLOAT` | 0.1 to 10 |
| Required | `grain_sat` | `FLOAT` | 0 to 1 |
| Required | `grain_shadows` | `FLOAT` | 0 to 1 |
| Required | `grain_highs` | `FLOAT` | 0 to 1 |
| Required | `blur_strength` | `INT` | 0 to 256 |
| Required | `blur_focus_spread` | `FLOAT` | 0.1 to 8 |
| Required | `focal_depth` | `FLOAT` | 0.0 to 1 |
| Optional | `depth_map` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-27"></a>

### LayerFilter: Film V2

Workflow ID `LayerFilter: FilmV2` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: Film V2 · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `center_x` | `FLOAT` | 0 to 1 |
| Required | `center_y` | `FLOAT` | 0 to 1 |
| Required | `saturation` | `FLOAT` | 0.01 to 3 |
| Required | `vignette_intensity` | `FLOAT` | 0 to 1 |
| Required | `grain_method` | `COMBO` | Dropdown |
| Required | `grain_power` | `FLOAT` | 0 to 1 |
| Required | `grain_scale` | `FLOAT` | 0.1 to 10 |
| Required | `grain_sat` | `FLOAT` | 0 to 1 |
| Required | `filmgrainer_shadows` | `FLOAT` | 0 to 1 |
| Required | `filmgrainer_highs` | `FLOAT` | 0 to 1 |
| Required | `blur_strength` | `INT` | 0 to 256 |
| Required | `blur_focus_spread` | `FLOAT` | 0.1 to 8 |
| Required | `focal_depth` | `FLOAT` | 0.0 to 1 |
| Optional | `depth_map` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-28"></a>

### LayerFilter: Gaussian Blur V2

Workflow ID `LayerFilter: GaussianBlurV2` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: Gaussian Blur V2 · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `blur` | `FLOAT` | 0 to 1000 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-29"></a>

### LayerFilter: GaussianBlur

Workflow ID `LayerFilter: GaussianBlur` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: GaussianBlur · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `blur` | `INT` | 1 to 999 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-30"></a>

### LayerFilter: HalfTone

Workflow ID `LayerFilter: HalfTone` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: HalfTone · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `dot_size` | `INT` | 4 to 100 |
| Required | `angle` | `FLOAT` | -90 to 90 |
| Required | `shape` | `COMBO` | Dropdown |
| Required | `dot_color` | `STRING` | Text |
| Required | `background_color` | `STRING` | Text |
| Required | `anti_aliasing` | `INT` | 0 to 4 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
