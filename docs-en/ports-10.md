# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: CropByMask](#node-91) | `LayerUtility: CropByMask` | 8 / 0 | `IMAGE` · `MASK` · `BOX` |
| [LayerUtility: CropByMask V2](#node-92) | `LayerUtility: CropByMask V2` | 9 / 1 | `IMAGE` · `MASK` · `BOX` |
| [LayerUtility: CropByMask V3](#node-93) | `LayerUtility: CropByMask V3` | 9 / 1 | `IMAGE` · `MASK` · `BOX` |
| [LayerUtility: ExtendCanvas](#node-94) | `LayerUtility: ExtendCanvas` | 7 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ExtendCanvas V2](#node-95) | `LayerUtility: ExtendCanvasV2` | 7 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: Flux Kontext Image Scale](#node-96) | `LayerUtility: FluxKontextImageScale` | 2 / 0 | `IMAGE` |
| [LayerUtility: Get Main Colors](#node-97) | `LayerUtility: GetMainColors` | 2 / 0 | `IMAGE` · `STRING` |
| [LayerUtility: Get Main Colors V2](#node-98) | `LayerUtility: GetMainColorsV2` | 2 / 0 | `IMAGE` · `STRING` |
| [LayerUtility: GetImageSize](#node-99) | `LayerUtility: GetImageSize` | 1 / 0 | `INT` · `BOX` |
| [LayerUtility: GradientImage](#node-100) | `LayerUtility: GradientImage` | 5 / 0 | `IMAGE` |

<a name="node-91"></a>

### LayerUtility: CropByMask

Workflow ID `LayerUtility: CropByMask` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: CropByMask · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask_for_crop` | `MASK` | Mask |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `detect` | `COMBO` | Dropdown |
| Required | `top_reserve` | `INT` | -9999 to 9999 |
| Required | `bottom_reserve` | `INT` | -9999 to 9999 |
| Required | `left_reserve` | `INT` | -9999 to 9999 |
| Required | `right_reserve` | `INT` | -9999 to 9999 |
| Output 1 | `croped_image` | `IMAGE` | Image batch |
| Output 2 | `croped_mask` | `MASK` | Mask |
| Output 3 | `crop_box` | `BOX` | — |
| Output 4 | `box_preview` | `IMAGE` | Image batch |

<a name="node-92"></a>

### LayerUtility: CropByMask V2

Workflow ID `LayerUtility: CropByMask V2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: CropByMask V2 · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `detect` | `COMBO` | Dropdown |
| Required | `top_reserve` | `INT` | -9999 to 9999 |
| Required | `bottom_reserve` | `INT` | -9999 to 9999 |
| Required | `left_reserve` | `INT` | -9999 to 9999 |
| Required | `right_reserve` | `INT` | -9999 to 9999 |
| Required | `round_to_multiple` | `COMBO` | Dropdown |
| Optional | `crop_box` | `BOX` | — |
| Output 1 | `croped_image` | `IMAGE` | Image batch |
| Output 2 | `croped_mask` | `MASK` | Mask |
| Output 3 | `crop_box` | `BOX` | — |
| Output 4 | `box_preview` | `IMAGE` | Image batch |

<a name="node-93"></a>

### LayerUtility: CropByMask V3

Workflow ID `LayerUtility: CropByMask V3` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: CropByMask V3 · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `detect` | `COMBO` | Dropdown |
| Required | `top_reserve` | `INT` | -9999 to 9999 |
| Required | `bottom_reserve` | `INT` | -9999 to 9999 |
| Required | `left_reserve` | `INT` | -9999 to 9999 |
| Required | `right_reserve` | `INT` | -9999 to 9999 |
| Required | `round_to_multiple` | `COMBO` | Dropdown |
| Optional | `crop_box` | `BOX` | — |
| Output 1 | `croped_image` | `IMAGE` | Image batch |
| Output 2 | `croped_mask` | `MASK` | Mask |
| Output 3 | `crop_box` | `BOX` | — |
| Output 4 | `box_preview` | `IMAGE` | Image batch |

<a name="node-94"></a>

### LayerUtility: ExtendCanvas

Workflow ID `LayerUtility: ExtendCanvas` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ExtendCanvas · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `top` | `INT` | 0 to 99999 |
| Required | `bottom` | `INT` | 0 to 99999 |
| Required | `left` | `INT` | 0 to 99999 |
| Required | `right` | `INT` | 0 to 99999 |
| Required | `color` | `COLOR` | — |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-95"></a>

### LayerUtility: ExtendCanvas V2

Workflow ID `LayerUtility: ExtendCanvasV2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ExtendCanvas V2 · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `top` | `INT` | -99999 to 99999 |
| Required | `bottom` | `INT` | -99999 to 99999 |
| Required | `left` | `INT` | -99999 to 99999 |
| Required | `right` | `INT` | -99999 to 99999 |
| Required | `color` | `STRING` | Text |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-96"></a>

### LayerUtility: Flux Kontext Image Scale

Workflow ID `LayerUtility: FluxKontextImageScale` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Flux Kontext Image Scale · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-97"></a>

### LayerUtility: Get Main Colors

Workflow ID `LayerUtility: GetMainColors` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Get Main Colors · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `k_means_algorithm` | `COMBO` | Dropdown |
| Output 1 | `preview_image` | `IMAGE` | Image batch |
| Output 2 | `color_1` | `STRING` | Text |
| Output 3 | `color_2` | `STRING` | Text |
| Output 4 | `color_3` | `STRING` | Text |
| Output 5 | `color_4` | `STRING` | Text |
| Output 6 | `color_5` | `STRING` | Text |

<a name="node-98"></a>

### LayerUtility: Get Main Colors V2

Workflow ID `LayerUtility: GetMainColorsV2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Get Main Colors V2 · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `k_means_algorithm` | `COMBO` | Dropdown |
| Output 1 | `preview_image` | `IMAGE` | Image batch |
| Output 2 | `color_1` | `STRING` | Text |
| Output 3 | `color_2` | `STRING` | Text |
| Output 4 | `color_3` | `STRING` | Text |
| Output 5 | `color_4` | `STRING` | Text |
| Output 6 | `color_5` | `STRING` | Text |

<a name="node-99"></a>

### LayerUtility: GetImageSize

Workflow ID `LayerUtility: GetImageSize` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: GetImageSize · wiring diagram](../docs-cn/art/node-099.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `width` | `INT` | Integer |
| Output 2 | `height` | `INT` | Integer |
| Output 3 | `original_size` | `BOX` | — |

<a name="node-100"></a>

### LayerUtility: GradientImage

Workflow ID `LayerUtility: GradientImage` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: GradientImage · wiring diagram](../docs-cn/art/node-100.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 4 to 99999 |
| Required | `height` | `INT` | 4 to 99999 |
| Required | `angle` | `INT` | -360 to 360 |
| Required | `start_color` | `STRING` | Text |
| Required | `end_color` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
