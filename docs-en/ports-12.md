# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: ImageBlend V2](#node-111) | `LayerUtility: ImageBlend V2` | 5 / 1 | `IMAGE` |
| [LayerUtility: ImageBlendAdvance](#node-112) | `LayerUtility: ImageBlendAdvance` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageBlendAdvance V2](#node-113) | `LayerUtility: ImageBlendAdvance V2` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageBlendAdvance V3](#node-114) | `LayerUtility: ImageBlendAdvance V3` | 12 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: ImageChannelMerge](#node-115) | `LayerUtility: ImageChannelMerge` | 4 / 1 | `IMAGE` |
| [LayerUtility: ImageChannelSplit](#node-116) | `LayerUtility: ImageChannelSplit` | 2 / 0 | `IMAGE` |
| [LayerUtility: ImageCombineAlpha](#node-117) | `LayerUtility: ImageCombineAlpha` | 2 / 0 | `IMAGE` |
| [LayerUtility: ImageHub](#node-118) | `LayerUtility: ImageHub` | 2 / 18 | `IMAGE` · `MASK` |
| [LayerUtility: ImageOpacity](#node-119) | `LayerUtility: ImageOpacity` | 3 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageRemoveAlpha](#node-120) | `LayerUtility: ImageRemoveAlpha` | 3 / 1 | `IMAGE` |

<a name="node-111"></a>

### LayerUtility: ImageBlend V2

Workflow ID `LayerUtility: ImageBlend V2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageBlend V2 · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-112"></a>

### LayerUtility: ImageBlendAdvance

Workflow ID `LayerUtility: ImageBlendAdvance` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageBlendAdvance · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `x_percent` | `FLOAT` | -999 to 999 |
| Required | `y_percent` | `FLOAT` | -999 to 999 |
| Required | `mirror` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.01 to 100 |
| Required | `aspect_ratio` | `FLOAT` | 0.01 to 100 |
| Required | `rotate` | `FLOAT` | -999999 to 999999 |
| Required | `transform_method` | `COMBO` | Dropdown |
| Required | `anti_aliasing` | `INT` | 0 to 16 |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-113"></a>

### LayerUtility: ImageBlendAdvance V2

Workflow ID `LayerUtility: ImageBlendAdvance V2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageBlendAdvance V2 · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `x_percent` | `FLOAT` | -999 to 999 |
| Required | `y_percent` | `FLOAT` | -999 to 999 |
| Required | `mirror` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.01 to 100 |
| Required | `aspect_ratio` | `FLOAT` | 0.01 to 100 |
| Required | `rotate` | `FLOAT` | -999999 to 999999 |
| Required | `transform_method` | `COMBO` | Dropdown |
| Required | `anti_aliasing` | `INT` | 0 to 16 |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-114"></a>

### LayerUtility: ImageBlendAdvance V3

Workflow ID `LayerUtility: ImageBlendAdvance V3` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageBlendAdvance V3 · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `x_percent` | `FLOAT` | -999 to 999 |
| Required | `y_percent` | `FLOAT` | -999 to 999 |
| Required | `mirror` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.01 to 100 |
| Required | `aspect_ratio` | `FLOAT` | 0.01 to 100 |
| Required | `rotate` | `FLOAT` | -999999 to 999999 |
| Required | `transform_method` | `COMBO` | Dropdown |
| Required | `anti_aliasing` | `INT` | 0 to 16 |
| Optional | `background_image` | `IMAGE` | Image batch |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-115"></a>

### LayerUtility: ImageChannelMerge

Workflow ID `LayerUtility: ImageChannelMerge` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageChannelMerge · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `channel_1` | `IMAGE` | Image batch |
| Required | `channel_2` | `IMAGE` | Image batch |
| Required | `channel_3` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `RGBA` / `YCbCr` / `LAB` / `HSV` |
| Optional | `channel_4` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-116"></a>

### LayerUtility: ImageChannelSplit

Workflow ID `LayerUtility: ImageChannelSplit` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageChannelSplit · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `RGBA` / `YCbCr` / `LAB` / `HSV` |
| Output 1 | `channel_1` | `IMAGE` | Image batch |
| Output 2 | `channel_2` | `IMAGE` | Image batch |
| Output 3 | `channel_3` | `IMAGE` | Image batch |
| Output 4 | `channel_4` | `IMAGE` | Image batch |

<a name="node-117"></a>

### LayerUtility: ImageCombineAlpha

Workflow ID `LayerUtility: ImageCombineAlpha` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageCombineAlpha · wiring diagram](../docs-cn/art/node-117.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `RGB_image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `RGBA_image` | `IMAGE` | Image batch |

<a name="node-118"></a>

### LayerUtility: ImageHub

Workflow ID `LayerUtility: ImageHub` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageHub · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `output` | `INT` | 1 to 9 |
| Required | `random_output` | `BOOLEAN` | Boolean |
| Optional | `input1_image` | `IMAGE` | Image batch |
| Optional | `input1_mask` | `MASK` | Mask |
| Optional | `input2_image` | `IMAGE` | Image batch |
| Optional | `input2_mask` | `MASK` | Mask |
| Optional | `input3_image` | `IMAGE` | Image batch |
| Optional | `input3_mask` | `MASK` | Mask |
| Optional | `input4_image` | `IMAGE` | Image batch |
| Optional | `input4_mask` | `MASK` | Mask |
| Optional | `input5_image` | `IMAGE` | Image batch |
| Optional | `input5_mask` | `MASK` | Mask |
| Optional | `input6_image` | `IMAGE` | Image batch |
| Optional | `input6_mask` | `MASK` | Mask |
| Optional | `input7_image` | `IMAGE` | Image batch |
| Optional | `input7_mask` | `MASK` | Mask |
| Optional | `input8_image` | `IMAGE` | Image batch |
| Optional | `input8_mask` | `MASK` | Mask |
| Optional | `input9_image` | `IMAGE` | Image batch |
| Optional | `input9_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-119"></a>

### LayerUtility: ImageOpacity

Workflow ID `LayerUtility: ImageOpacity` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageOpacity · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-120"></a>

### LayerUtility: ImageRemoveAlpha

Workflow ID `LayerUtility: ImageRemoveAlpha` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageRemoveAlpha · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `RGBA_image` | `IMAGE` | Image batch |
| Required | `fill_background` | `BOOLEAN` | Boolean |
| Required | `background_color` | `STRING` | Text |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `RGB_image` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
