# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerMask: Image To Mask](#node-41) | `LayerMask: ImageToMask` | 6 / 1 | `MASK` |
| [LayerMask: Load Segformer Model](#node-42) | `LayerMask: LoadSegformerModel` | 2 / 0 | `LS_SEGFORMER_MODEL` |
| [LayerMask: Mask Box Detect](#node-43) | `LayerMask: MaskBoxDetect` | 5 / 0 | `IMAGE` · `FLOAT` · `INT` … |
| [LayerMask: Mask Box Extend](#node-44) | `LayerMask: MaskBoxExtend` | 6 / 0 | `MASK` · `FLOAT` · `INT` … |
| [LayerMask: Mask by Color](#node-45) | `LayerMask: MaskByColor` | 7 / 1 | `MASK` |
| [LayerMask: Mask Grain](#node-46) | `LayerMask: MaskGrain` | 3 / 0 | `MASK` |
| [LayerMask: MaskEdgeShrink](#node-47) | `LayerMask: MaskEdgeShrink` | 6 / 0 | `MASK` |
| [LayerMask: MaskEdgeUltraDetail](#node-48) | `LayerMask: MaskEdgeUltraDetail` | 9 / 0 | `IMAGE` · `MASK` |
| [LayerMask: MaskEdgeUltraDetail V2](#node-49) | `LayerMask: MaskEdgeUltraDetail V2` | 12 / 0 | `IMAGE` · `MASK` |
| [LayerMask: MaskEdgeUltraDetail V3](#node-50) | `LayerMask: MaskEdgeUltraDetail V3` | 16 / 1 | `IMAGE` · `MASK` |

<a name="node-41"></a>

### LayerMask: Image To Mask

Workflow ID `LayerMask: ImageToMask` · Menu `😺dzNodes/LayerMask`

![LayerMask: Image To Mask · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `channel` | `COMBO` | Dropdown |
| Required | `black_point` | `INT` | 0 to 255 |
| Required | `white_point` | `INT` | 0 to 255 |
| Required | `gray_point` | `FLOAT` | 0.01 to 9.99 |
| Required | `invert_output_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-42"></a>

### LayerMask: Load Segformer Model

Workflow ID `LayerMask: LoadSegformerModel` · Menu `😺dzNodes/LayerMask`

![LayerMask: Load Segformer Model · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| Output 1 | `segfromer_model` | `LS_SEGFORMER_MODEL` | — |

<a name="node-43"></a>

### LayerMask: Mask Box Detect

Workflow ID `LayerMask: MaskBoxDetect` · Menu `😺dzNodes/LayerMask`

![LayerMask: Mask Box Detect · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `detect` | `COMBO` | Dropdown |
| Required | `x_adjust` | `INT` | -9999 to 9999 |
| Required | `y_adjust` | `INT` | -9999 to 9999 |
| Required | `scale_adjust` | `FLOAT` | 0.01 to 100 |
| Output 1 | `box_preview` | `IMAGE` | Image batch |
| Output 2 | `x_percent` | `FLOAT` | Float |
| Output 3 | `y_percent` | `FLOAT` | Float |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |
| Output 6 | `x` | `INT` | Integer |
| Output 7 | `y` | `INT` | Integer |
| Output 8 | `crop_box` | `BOX` | — |

<a name="node-44"></a>

### LayerMask: Mask Box Extend

Workflow ID `LayerMask: MaskBoxExtend` · Menu `😺dzNodes/LayerMask`

![LayerMask: Mask Box Extend · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `crop_box` | `BOX` | — |
| Required | `top_extend` | `FLOAT` | -9999 to 9999 |
| Required | `bottem_extend` | `FLOAT` | -9999 to 9999 |
| Required | `left_extend` | `FLOAT` | -9999 to 9999 |
| Required | `right_extend` | `FLOAT` | -9999 to 9999 |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `x_percent` | `FLOAT` | Float |
| Output 3 | `y_percent` | `FLOAT` | Float |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |
| Output 6 | `x` | `INT` | Integer |
| Output 7 | `y` | `INT` | Integer |
| Output 8 | `crop_box` | `BOX` | — |

<a name="node-45"></a>

### LayerMask: Mask by Color

Workflow ID `LayerMask: MaskByColor` · Menu `😺dzNodes/LayerMask`

![LayerMask: Mask by Color · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `color` | `COLOR` | — |
| Required | `color_in_HEX` | `STRING` | Text |
| Required | `threshold` | `INT` | 0 to 100 |
| Required | `fix_gap` | `INT` | 0 to 32 |
| Required | `fix_threshold` | `FLOAT` | 0.01 to 0.99 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-46"></a>

### LayerMask: Mask Grain

Workflow ID `LayerMask: MaskGrain` · Menu `😺dzNodes/LayerMask`

![LayerMask: Mask Grain · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `grain` | `INT` | 0 to 127 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-47"></a>

### LayerMask: MaskEdgeShrink

Workflow ID `LayerMask: MaskEdgeShrink` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskEdgeShrink · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `shrink_level` | `INT` | 0 to 16 |
| Required | `soft` | `INT` | 0 to 64 |
| Required | `edge_shrink` | `INT` | 0 to 999 |
| Required | `edge_reserve` | `INT` | 0 to 100 |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-48"></a>

### LayerMask: MaskEdgeUltraDetail

Workflow ID `LayerMask: MaskEdgeUltraDetail` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskEdgeUltraDetail · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `method` | `COMBO` | `PyMatting` / `OpenCV-GuidedFilter` |
| Required | `mask_grow` | `INT` | -999 to 999 |
| Required | `fix_gap` | `INT` | 0 to 32 |
| Required | `fix_threshold` | `FLOAT` | 0.01 to 0.99 |
| Required | `detail_range` | `INT` | 1 to 256 |
| Required | `black_point` | `FLOAT` | 0.01 to 0.98 |
| Required | `white_point` | `FLOAT` | 0.02 to 0.99 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-49"></a>

### LayerMask: MaskEdgeUltraDetail V2

Workflow ID `LayerMask: MaskEdgeUltraDetail V2` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskEdgeUltraDetail V2 · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `method` | `COMBO` | Dropdown |
| Required | `mask_grow` | `INT` | 0 to 256 |
| Required | `fix_gap` | `INT` | 0 to 32 |
| Required | `fix_threshold` | `FLOAT` | 0.01 to 0.99 |
| Required | `edge_erode` | `INT` | 1 to 255 |
| Required | `edte_dilate` | `INT` | 1 to 255 |
| Required | `black_point` | `FLOAT` | 0.01 to 0.98 |
| Required | `white_point` | `FLOAT` | 0.02 to 0.99 |
| Required | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| Required | `max_megapixels` | `FLOAT` | 1 to 999 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-50"></a>

### LayerMask: MaskEdgeUltraDetail V3

Workflow ID `LayerMask: MaskEdgeUltraDetail V3` · Menu `😺dzNodes/LayerMask`

![LayerMask: MaskEdgeUltraDetail V3 · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `method` | `COMBO` | Dropdown |
| Required | `mask_grow` | `INT` | 0 to 256 |
| Required | `fix_gap` | `INT` | 0 to 32 |
| Required | `fix_threshold` | `FLOAT` | 0.01 to 0.99 |
| Required | `mask_edge_erode` | `INT` | 1 to 512 |
| Required | `mask_edge_dilate` | `INT` | 1 to 512 |
| Required | `transparent_trimap_erode` | `INT` | 1 to 1024 |
| Required | `transparent_trimap_dilate` | `INT` | 1 to 1024 |
| Required | `trimap_blur` | `INT` | 1 to 512 |
| Required | `black_point` | `FLOAT` | 0.01 to 0.98 |
| Required | `white_point` | `FLOAT` | 0.02 to 0.99 |
| Required | `spread_mask_grow` | `INT` | -999 to 999 |
| Required | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| Required | `max_megapixels` | `FLOAT` | 1 to 999 |
| Optional | `transparent_trimap` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
