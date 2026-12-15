# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerFilter: HDR Effects](#node-31) | `LayerFilter: HDREffects` | 7 / 0 | `IMAGE` |
| [LayerFilter: LightLeak](#node-32) | `LayerFilter: LightLeak` | 6 / 0 | `IMAGE` |
| [LayerFilter: MotionBlur](#node-33) | `LayerFilter: MotionBlur` | 3 / 0 | `IMAGE` |
| [LayerFilter: Sharp &amp; Soft](#node-34) | `LayerFilter: Sharp & Soft` | 2 / 0 | `IMAGE` |
| [LayerFilter: SkinBeauty](#node-35) | `LayerFilter: SkinBeauty` | 4 / 0 | `IMAGE` · `MASK` |
| [LayerFilter: SoftLight](#node-36) | `LayerFilter: SoftLight` | 4 / 0 | `IMAGE` |
| [LayerFilter: WaterColor](#node-37) | `LayerFilter: WaterColor` | 3 / 0 | `IMAGE` |
| [LayerMask: BlendIf Mask](#node-38) | `LayerMask: BlendIf Mask` | 7 / 1 | `MASK` |
| [LayerMask: CreateGradientMask](#node-39) | `LayerMask: CreateGradientMask` | 6 / 1 | `MASK` |
| [LayerMask: DrawRoundedRectangle](#node-40) | `LayerMask: DrawRoundedRectangle` | 4 / 1 | `MASK` |

<a name="node-31"></a>

### LayerFilter: HDR Effects

Workflow ID `LayerFilter: HDREffects` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: HDR Effects · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `hdr_intensity` | `FLOAT` | 0.0 to 5.0 |
| Required | `shadow_intensity` | `FLOAT` | 0.0 to 1.0 |
| Required | `highlight_intensity` | `FLOAT` | 0.0 to 1.0 |
| Required | `gamma_intensity` | `FLOAT` | 0.0 to 1.0 |
| Required | `contrast` | `FLOAT` | 0.0 to 1.0 |
| Required | `enhance_color` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-32"></a>

### LayerFilter: LightLeak

Workflow ID `LayerFilter: LightLeak` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: LightLeak · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `light` | `COMBO` | Dropdown |
| Required | `corner` | `COMBO` | Dropdown |
| Required | `hue` | `INT` | -255 to 255 |
| Required | `saturation` | `INT` | -255 to 255 |
| Required | `opacity` | `INT` | 0 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-33"></a>

### LayerFilter: MotionBlur

Workflow ID `LayerFilter: MotionBlur` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: MotionBlur · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `angle` | `INT` | -90 to 90 |
| Required | `blur` | `INT` | 1 to 999 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-34"></a>

### LayerFilter: Sharp &amp; Soft

Workflow ID `LayerFilter: Sharp & Soft` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: Sharp & Soft · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `enhance` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-35"></a>

### LayerFilter: SkinBeauty

Workflow ID `LayerFilter: SkinBeauty` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: SkinBeauty · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `smooth` | `INT` | 1 to 64 |
| Required | `threshold` | `INT` | -255 to 255 |
| Required | `opacity` | `INT` | 0 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `beauty_mask` | `MASK` | Mask |

<a name="node-36"></a>

### LayerFilter: SoftLight

Workflow ID `LayerFilter: SoftLight` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: SoftLight · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `soft` | `FLOAT` | 0.2 to 10 |
| Required | `threshold` | `INT` | -255 to 255 |
| Required | `opacity` | `INT` | 0 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-37"></a>

### LayerFilter: WaterColor

Workflow ID `LayerFilter: WaterColor` · Menu `😺dzNodes/LayerFilter`

![LayerFilter: WaterColor · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `line_density` | `INT` | 1 to 100 |
| Required | `opacity` | `INT` | 0 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-38"></a>

### LayerMask: BlendIf Mask

Workflow ID `LayerMask: BlendIf Mask` · Menu `😺dzNodes/LayerMask`

![LayerMask: BlendIf Mask · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_if` | `COMBO` | Dropdown |
| Required | `black_point` | `INT` | 0 to 254 |
| Required | `black_range` | `INT` | 0 to 255 |
| Required | `white_point` | `INT` | 1 to 255 |
| Required | `white_range` | `INT` | 0 to 255 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-39"></a>

### LayerMask: CreateGradientMask

Workflow ID `LayerMask: CreateGradientMask` · Menu `😺dzNodes/LayerMask`

![LayerMask: CreateGradientMask · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 4 to 99999 |
| Required | `height` | `INT` | 4 to 99999 |
| Required | `gradient_side` | `COMBO` | Dropdown |
| Required | `gradient_scale` | `INT` | 1 to 9999 |
| Required | `gradient_offset` | `INT` | -9999 to 9999 |
| Required | `opacity` | `INT` | 0 to 100 |
| Optional | `size_as` | `*` | Wildcard |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-40"></a>

### LayerMask: DrawRoundedRectangle

Workflow ID `LayerMask: DrawRoundedRectangle` · Menu `😺dzNodes/LayerMask`

![LayerMask: DrawRoundedRectangle · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `rounded_rect_radius` | `INT` | 0 to 100 |
| Required | `anti_aliasing` | `INT` | 0 to 16 |
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Optional | `size_as` | `*` | Wildcard |
| Output 1 | `mask` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
