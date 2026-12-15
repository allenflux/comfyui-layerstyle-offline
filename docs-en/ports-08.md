# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerStyle: DropShadow](#node-71) | `LayerStyle: DropShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V2](#node-72) | `LayerStyle: DropShadow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V3](#node-73) | `LayerStyle: DropShadow V3` | 9 / 2 | `IMAGE` |
| [LayerStyle: Gradient Map](#node-74) | `LayerStyle: Gradient Map` | 6 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay](#node-75) | `LayerStyle: GradientOverlay` | 10 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay V2](#node-76) | `LayerStyle: GradientOverlay V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow](#node-77) | `LayerStyle: InnerGlow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow V2](#node-78) | `LayerStyle: InnerGlow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow](#node-79) | `LayerStyle: InnerShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow V2](#node-80) | `LayerStyle: InnerShadow V2` | 10 / 1 | `IMAGE` |

<a name="node-71"></a>

### LayerStyle: DropShadow

Workflow ID `LayerStyle: DropShadow` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: DropShadow · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `distance_x` | `INT` | -9999 to 9999 |
| Required | `distance_y` | `INT` | -9999 to 9999 |
| Required | `grow` | `INT` | -9999 to 9999 |
| Required | `blur` | `INT` | 0 to 100 |
| Required | `shadow_color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-72"></a>

### LayerStyle: DropShadow V2

Workflow ID `LayerStyle: DropShadow V2` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: DropShadow V2 · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `distance_x` | `INT` | -9999 to 9999 |
| Required | `distance_y` | `INT` | -9999 to 9999 |
| Required | `grow` | `INT` | -9999 to 9999 |
| Required | `blur` | `INT` | 0 to 100 |
| Required | `shadow_color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-73"></a>

### LayerStyle: DropShadow V3

Workflow ID `LayerStyle: DropShadow V3` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: DropShadow V3 · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `distance_x` | `INT` | -9999 to 9999 |
| Required | `distance_y` | `INT` | -9999 to 9999 |
| Required | `grow` | `INT` | -9999 to 9999 |
| Required | `blur` | `INT` | 0 to 1000 |
| Required | `shadow_color` | `STRING` | Text |
| Optional | `background_image` | `IMAGE` | Image batch |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-74"></a>

### LayerStyle: Gradient Map

Workflow ID `LayerStyle: Gradient Map` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: Gradient Map · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `start_color` | `STRING` | Text |
| Required | `mid_color` | `STRING` | Text |
| Required | `end_color` | `STRING` | Text |
| Required | `mid_point` | `FLOAT` | 0.0 to 1.0 |
| Required | `opacity` | `INT` | 0 to 100 |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `gradient` | `IMAGE` | Image batch |

<a name="node-75"></a>

### LayerStyle: GradientOverlay

Workflow ID `LayerStyle: GradientOverlay` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: GradientOverlay · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `start_color` | `STRING` | Text |
| Required | `start_alpha` | `INT` | 0 to 255 |
| Required | `end_color` | `STRING` | Text |
| Required | `end_alpha` | `INT` | 0 to 255 |
| Required | `angle` | `INT` | -180 to 180 |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-76"></a>

### LayerStyle: GradientOverlay V2

Workflow ID `LayerStyle: GradientOverlay V2` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: GradientOverlay V2 · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `start_color` | `STRING` | Text |
| Required | `start_alpha` | `INT` | 0 to 255 |
| Required | `end_color` | `STRING` | Text |
| Required | `end_alpha` | `INT` | 0 to 255 |
| Required | `angle` | `INT` | -180 to 180 |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-77"></a>

### LayerStyle: InnerGlow

Workflow ID `LayerStyle: InnerGlow` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: InnerGlow · wiring diagram](../docs-cn/art/node-077.svg)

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

<a name="node-78"></a>

### LayerStyle: InnerGlow V2

Workflow ID `LayerStyle: InnerGlow V2` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: InnerGlow V2 · wiring diagram](../docs-cn/art/node-078.svg)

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

<a name="node-79"></a>

### LayerStyle: InnerShadow

Workflow ID `LayerStyle: InnerShadow` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: InnerShadow · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `distance_x` | `INT` | -9999 to 9999 |
| Required | `distance_y` | `INT` | -9999 to 9999 |
| Required | `grow` | `INT` | -9999 to 9999 |
| Required | `blur` | `INT` | 0 to 100 |
| Required | `shadow_color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-80"></a>

### LayerStyle: InnerShadow V2

Workflow ID `LayerStyle: InnerShadow V2` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: InnerShadow V2 · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `distance_x` | `INT` | -9999 to 9999 |
| Required | `distance_y` | `INT` | -9999 to 9999 |
| Required | `grow` | `INT` | -9999 to 9999 |
| Required | `blur` | `INT` | 0 to 100 |
| Required | `shadow_color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
