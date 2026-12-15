# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerMask: MaskGradient](#node-51) | `LayerMask: MaskGradient` | 6 / 0 | `MASK` |
| [LayerMask: MaskGrow](#node-52) | `LayerMask: MaskGrow` | 4 / 0 | `MASK` |
| [LayerMask: MaskInvert](#node-53) | `LayerMask: MaskInvert` | 1 / 0 | `MASK` |
| [LayerMask: MaskMotionBlur](#node-54) | `LayerMask: MaskMotionBlur` | 4 / 0 | `MASK` |
| [LayerMask: MaskPreview](#node-55) | `LayerMask: MaskPreview` | 1 / 0 | `IMAGE` |
| [LayerMask: MaskStroke](#node-56) | `LayerMask: MaskStroke` | 5 / 0 | `MASK` |
| [LayerMask: PixelSpread](#node-57) | `LayerMask: PixelSpread` | 3 / 1 | `IMAGE` |
| [LayerMask: RemBgUltra](#node-58) | `LayerMask: RemBgUltra` | 5 / 0 | `IMAGE` · `MASK` |
| [LayerMask: RmBgUltra V2](#node-59) | `LayerMask: RmBgUltra V2` | 9 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Segformer B2 Clothes Ultra](#node-60) | `LayerMask: SegformerB2ClothesUltra` | 25 / 0 | `IMAGE` · `MASK` |

<a name="node-51"></a>

### LayerMask: MaskGradient

Workflow ID `LayerMask: MaskGradient` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskGradient · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `gradient_side` | `COMBO` | Dropdown |
| Required | `gradient_scale` | `INT` | 1 to 9999 |
| Required | `gradient_offset` | `INT` | -9999 to 9999 |
| Required | `opacity` | `INT` | 0 to 100 |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-52"></a>

### LayerMask: MaskGrow

Workflow ID `LayerMask: MaskGrow` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskGrow · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `grow` | `INT` | -999 to 999 |
| Required | `blur` | `INT` | 0 to 999 |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-53"></a>

### LayerMask: MaskInvert

Workflow ID `LayerMask: MaskInvert` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskInvert · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-54"></a>

### LayerMask: MaskMotionBlur

Workflow ID `LayerMask: MaskMotionBlur` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskMotionBlur · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blur` | `INT` | 1 to 9999 |
| Required | `angle` | `FLOAT` | -360 to 360 |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-55"></a>

### LayerMask: MaskPreview

Workflow ID `LayerMask: MaskPreview` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskPreview · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `images` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-56"></a>

### LayerMask: MaskStroke

Workflow ID `LayerMask: MaskStroke` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskStroke · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `stroke_grow` | `INT` | -999 to 999 |
| Required | `stroke_width` | `INT` | 0 to 999 |
| Required | `blur` | `INT` | 0 to 100 |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-57"></a>

### LayerMask: PixelSpread

Workflow ID `LayerMask: PixelSpread` · Menu `😺dzNodes/LayerMask`

![LayerMask: PixelSpread · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `mask_grow` | `INT` | -999 to 999 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-58"></a>

### LayerMask: RemBgUltra

Workflow ID `LayerMask: RemBgUltra` · Menu `😺dzNodes/LayerMask`

![LayerMask: RemBgUltra · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `detail_range` | `INT` | 1 to 256 |
| Required | `black_point` | `FLOAT` | 0.01 to 0.98 |
| Required | `white_point` | `FLOAT` | 0.02 to 0.99 |
| Required | `process_detail` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-59"></a>

### LayerMask: RmBgUltra V2

Workflow ID `LayerMask: RmBgUltra V2` · Menu `😺dzNodes/LayerMask`

![LayerMask: RmBgUltra V2 · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `detail_method` | `COMBO` | Dropdown |
| Required | `detail_erode` | `INT` | 1 to 255 |
| Required | `detail_dilate` | `INT` | 1 to 255 |
| Required | `black_point` | `FLOAT` | 0.01 to 0.98 |
| Required | `white_point` | `FLOAT` | 0.02 to 0.99 |
| Required | `process_detail` | `BOOLEAN` | Boolean |
| Required | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| Required | `max_megapixels` | `FLOAT` | 1 to 999 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-60"></a>

### LayerMask: Segformer B2 Clothes Ultra

Workflow ID `LayerMask: SegformerB2ClothesUltra` · Menu `😺dzNodes/LayerMask`

![LayerMask: Segformer B2 Clothes Ultra · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `face` | `BOOLEAN` | Boolean |
| Required | `hair` | `BOOLEAN` | Boolean |
| Required | `hat` | `BOOLEAN` | Boolean |
| Required | `sunglass` | `BOOLEAN` | Boolean |
| Required | `left_arm` | `BOOLEAN` | Boolean |
| Required | `right_arm` | `BOOLEAN` | Boolean |
| Required | `left_leg` | `BOOLEAN` | Boolean |
| Required | `right_leg` | `BOOLEAN` | Boolean |
| Required | `upper_clothes` | `BOOLEAN` | Boolean |
| Required | `skirt` | `BOOLEAN` | Boolean |
| Required | `pants` | `BOOLEAN` | Boolean |
| Required | `dress` | `BOOLEAN` | Boolean |
| Required | `belt` | `BOOLEAN` | Boolean |
| Required | `shoe` | `BOOLEAN` | Boolean |
| Required | `bag` | `BOOLEAN` | Boolean |
| Required | `scarf` | `BOOLEAN` | Boolean |
| Required | `detail_method` | `COMBO` | Dropdown |
| Required | `detail_erode` | `INT` | 1 to 255 |
| Required | `detail_dilate` | `INT` | 1 to 255 |
| Required | `black_point` | `FLOAT` | 0.01 to 0.98 |
| Required | `white_point` | `FLOAT` | 0.02 to 0.99 |
| Required | `process_detail` | `BOOLEAN` | Boolean |
| Required | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| Required | `max_megapixels` | `FLOAT` | 1 to 999 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
