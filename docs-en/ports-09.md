# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerStyle: OuterGlow](#node-81) | `LayerStyle: OuterGlow` | 10 / 1 | `IMAGE` |
| [LayerStyle: OuterGlow V2](#node-82) | `LayerStyle: OuterGlow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: Stroke](#node-83) | `LayerStyle: Stroke` | 9 / 1 | `IMAGE` |
| [LayerStyle: Stroke V2](#node-84) | `LayerStyle: Stroke V2` | 9 / 1 | `IMAGE` |
| [LayerUtility: Check Mask](#node-85) | `LayerUtility: CheckMask` | 3 / 0 | `BOOLEAN` |
| [LayerUtility: Check Mask V2](#node-86) | `LayerUtility: CheckMaskV2` | 4 / 0 | `BOOLEAN` |
| [LayerUtility: ColorImage](#node-87) | `LayerUtility: ColorImage` | 3 / 0 | `IMAGE` |
| [LayerUtility: ColorImage V2](#node-88) | `LayerUtility: ColorImage V2` | 4 / 1 | `IMAGE` |
| [LayerUtility: ColorPicker](#node-89) | `LayerUtility: ColorPicker` | 2 / 0 | `STRING` |
| [LayerUtility: CropBoxResolve](#node-90) | `LayerUtility: CropBoxResolve` | 1 / 0 | `INT` |

<a name="node-81"></a>

### LayerStyle: OuterGlow

Workflow ID `LayerStyle: OuterGlow` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: OuterGlow · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `brightness` | `INT` | 2 to 20 |
| Required | `glow_range` | `INT` | -9999 to 9999 |
| Required | `blur` | `INT` | 0 to 9999 |
| Required | `light_color` | `STRING` | Text |
| Required | `glow_color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-82"></a>

### LayerStyle: OuterGlow V2

Workflow ID `LayerStyle: OuterGlow V2` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: OuterGlow V2 · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `brightness` | `INT` | 2 to 20 |
| Required | `glow_range` | `INT` | -9999 to 9999 |
| Required | `blur` | `INT` | 0 to 9999 |
| Required | `light_color` | `STRING` | Text |
| Required | `glow_color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-83"></a>

### LayerStyle: Stroke

Workflow ID `LayerStyle: Stroke` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: Stroke · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `stroke_grow` | `INT` | -999 to 999 |
| Required | `stroke_width` | `INT` | 0 to 999 |
| Required | `blur` | `INT` | 0 to 100 |
| Required | `stroke_color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-84"></a>

### LayerStyle: Stroke V2

Workflow ID `LayerStyle: Stroke V2` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: Stroke V2 · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `stroke_grow` | `INT` | -999 to 999 |
| Required | `stroke_width` | `INT` | 0 to 999 |
| Required | `blur` | `INT` | 0 to 100 |
| Required | `stroke_color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-85"></a>

### LayerUtility: Check Mask

Workflow ID `LayerUtility: CheckMask` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Check Mask · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `white_point` | `INT` | 1 to 254 |
| Required | `area_percent` | `INT` | 1 to 99 |
| Output 1 | `bool` | `BOOLEAN` | Boolean |

<a name="node-86"></a>

### LayerUtility: Check Mask V2

Workflow ID `LayerUtility: CheckMaskV2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Check Mask V2 · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `method` | `COMBO` | `simple` / `detect_percent` |
| Required | `white_point` | `INT` | 1 to 254 |
| Required | `area_percent` | `FLOAT` | 0 to 100 |
| Output 1 | `bool` | `BOOLEAN` | Boolean |

<a name="node-87"></a>

### LayerUtility: ColorImage

Workflow ID `LayerUtility: ColorImage` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ColorImage · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 4 to 99999 |
| Required | `height` | `INT` | 4 to 99999 |
| Required | `color` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-88"></a>

### LayerUtility: ColorImage V2

Workflow ID `LayerUtility: ColorImage V2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ColorImage V2 · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `size` | `COMBO` | Dropdown |
| Required | `custom_width` | `INT` | 4 to 99999 |
| Required | `custom_height` | `INT` | 4 to 99999 |
| Required | `color` | `STRING` | Text |
| Optional | `size_as` | `*` | Wildcard |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-89"></a>

### LayerUtility: ColorPicker

Workflow ID `LayerUtility: ColorPicker` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ColorPicker · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color` | `COLOR` | — |
| Required | `mode` | `COMBO` | `HEX` / `DEC` |
| Output 1 | `value` | `STRING` | Text |

<a name="node-90"></a>

### LayerUtility: CropBoxResolve

Workflow ID `LayerUtility: CropBoxResolve` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: CropBoxResolve · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `crop_box` | `BOX` | — |
| Output 1 | `x` | `INT` | Integer |
| Output 2 | `y` | `INT` | Integer |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
