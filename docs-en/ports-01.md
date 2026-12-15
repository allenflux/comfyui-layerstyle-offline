# LayerStyle · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerColor: AutoAdjust](#node-1) | `LayerColor: AutoAdjust` | 8 / 0 | `IMAGE` |
| [LayerColor: AutoAdjust V2](#node-2) | `LayerColor: AutoAdjustV2` | 9 / 1 | `IMAGE` |
| [LayerColor: AutoBrightness](#node-3) | `LayerColor: AutoBrightness` | 3 / 1 | `IMAGE` |
| [LayerColor: Brightness &amp; Contrast](#node-4) | `LayerColor: Brightness & Contrast` | 4 / 0 | `IMAGE` |
| [LayerColor: Brightness Contrast V2](#node-5) | `LayerColor: BrightnessContrastV2` | 4 / 0 | `IMAGE` |
| [LayerColor: Color of Shadow &amp; Highlight](#node-6) | `LayerColor: Color of Shadow & Highlight` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorAdapter](#node-7) | `LayerColor: ColorAdapter` | 3 / 0 | `IMAGE` |
| [LayerColor: ColorBalance](#node-8) | `LayerColor: ColorBalance` | 4 / 0 | `IMAGE` |
| [LayerColor: Colorof Shadow Highlight V2](#node-9) | `LayerColor: ColorofShadowHighlightV2` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorTemperature](#node-10) | `LayerColor: ColorTemperature` | 2 / 0 | `IMAGE` |

<a name="node-1"></a>

### LayerColor: AutoAdjust

Workflow ID `LayerColor: AutoAdjust` · Menu `😺dzNodes/LayerColor`

![LayerColor: AutoAdjust · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `strength` | `INT` | 0 to 100 |
| Required | `brightness` | `INT` | -100 to 100 |
| Required | `contrast` | `INT` | -100 to 100 |
| Required | `saturation` | `INT` | -100 to 100 |
| Required | `red` | `INT` | -100 to 100 |
| Required | `green` | `INT` | -100 to 100 |
| Required | `blue` | `INT` | -100 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-2"></a>

### LayerColor: AutoAdjust V2

Workflow ID `LayerColor: AutoAdjustV2` · Menu `😺dzNodes/LayerColor`

![LayerColor: AutoAdjust V2 · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `strength` | `INT` | 0 to 100 |
| Required | `brightness` | `INT` | -100 to 100 |
| Required | `contrast` | `INT` | -100 to 100 |
| Required | `saturation` | `INT` | -100 to 100 |
| Required | `red` | `INT` | -100 to 100 |
| Required | `green` | `INT` | -100 to 100 |
| Required | `blue` | `INT` | -100 to 100 |
| Required | `mode` | `COMBO` | `RGB` / `lum + sat` / `mono` / `luminance` / `saturation` |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-3"></a>

### LayerColor: AutoBrightness

Workflow ID `LayerColor: AutoBrightness` · Menu `😺dzNodes/LayerColor`

![LayerColor: AutoBrightness · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `strength` | `INT` | 0 to 100 |
| Required | `saturation` | `INT` | -255 to 255 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-4"></a>

### LayerColor: Brightness &amp; Contrast

Workflow ID `LayerColor: Brightness & Contrast` · Menu `😺dzNodes/LayerColor`

![LayerColor: Brightness & Contrast · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `brightness` | `FLOAT` | 0.0 to 3 |
| Required | `contrast` | `FLOAT` | 0.0 to 3 |
| Required | `saturation` | `FLOAT` | 0.0 to 3 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-5"></a>

### LayerColor: Brightness Contrast V2

Workflow ID `LayerColor: BrightnessContrastV2` · Menu `😺dzNodes/LayerColor`

![LayerColor: Brightness Contrast V2 · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `brightness` | `FLOAT` | 0.0 to 3 |
| Required | `contrast` | `FLOAT` | 0.0 to 3 |
| Required | `saturation` | `FLOAT` | 0.0 to 3 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-6"></a>

### LayerColor: Color of Shadow &amp; Highlight

Workflow ID `LayerColor: Color of Shadow & Highlight` · Menu `😺dzNodes/LayerColor`

![LayerColor: Color of Shadow & Highlight · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `shadow_brightness` | `FLOAT` | 0.0 to 3 |
| Required | `shadow_saturation` | `FLOAT` | 0.0 to 3 |
| Required | `shadow_hue` | `INT` | -255 to 255 |
| Required | `shadow_level_offset` | `INT` | -99 to 99 |
| Required | `shadow_range` | `FLOAT` | 0.01 to 0.99 |
| Required | `highlight_brightness` | `FLOAT` | 0.0 to 3 |
| Required | `highlight_saturation` | `FLOAT` | 0.0 to 3 |
| Required | `highlight_hue` | `INT` | -255 to 255 |
| Required | `highlight_level_offset` | `INT` | -99 to 99 |
| Required | `highlight_range` | `FLOAT` | 0.01 to 0.99 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-7"></a>

### LayerColor: ColorAdapter

Workflow ID `LayerColor: ColorAdapter` · Menu `😺dzNodes/LayerColor`

![LayerColor: ColorAdapter · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `color_ref_image` | `IMAGE` | Image batch |
| Required | `opacity` | `INT` | 0 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-8"></a>

### LayerColor: ColorBalance

Workflow ID `LayerColor: ColorBalance` · Menu `😺dzNodes/LayerColor`

![LayerColor: ColorBalance · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `cyan_red` | `FLOAT` | -1.0 to 1.0 |
| Required | `magenta_green` | `FLOAT` | -1.0 to 1.0 |
| Required | `yellow_blue` | `FLOAT` | -1.0 to 1.0 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-9"></a>

### LayerColor: Colorof Shadow Highlight V2

Workflow ID `LayerColor: ColorofShadowHighlightV2` · Menu `😺dzNodes/LayerColor`

![LayerColor: Colorof Shadow Highlight V2 · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `shadow_brightness` | `FLOAT` | 0.0 to 3 |
| Required | `shadow_saturation` | `FLOAT` | 0.0 to 3 |
| Required | `shadow_hue` | `INT` | -255 to 255 |
| Required | `shadow_level_offset` | `INT` | -99 to 99 |
| Required | `shadow_range` | `FLOAT` | 0.01 to 0.99 |
| Required | `highlight_brightness` | `FLOAT` | 0.0 to 3 |
| Required | `highlight_saturation` | `FLOAT` | 0.0 to 3 |
| Required | `highlight_hue` | `INT` | -255 to 255 |
| Required | `highlight_level_offset` | `INT` | -99 to 99 |
| Required | `highlight_range` | `FLOAT` | 0.01 to 0.99 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-10"></a>

### LayerColor: ColorTemperature

Workflow ID `LayerColor: ColorTemperature` · Menu `😺dzNodes/LayerColor`

![LayerColor: ColorTemperature · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `temperature` | `FLOAT` | -100 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Next](ports-02.md)
