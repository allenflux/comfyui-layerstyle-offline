# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: GradientImage V2](#node-101) | `LayerUtility: GradientImage V2` | 6 / 1 | `IMAGE` |
| [LayerUtility: H/L Frequency Detail Restore](#node-102) | `LayerUtility: HLFrequencyDetailRestore` | 5 / 1 | `IMAGE` |
| [LayerUtility: IC Mask](#node-103) | `LayerUtility: ICMask` | 4 / 3 | `IMAGE` · `MASK` · `ICMASK_DATA` |
| [LayerUtility: IC Mask Crop Back](#node-104) | `LayerUtility: ICMaskCropBack` | 2 / 0 | `IMAGE` |
| [LayerUtility: Image Composite Handle Mask](#node-105) | `LayerUtility: ImageCompositeHandleMask` | 21 / 1 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: Image Mask Scale As](#node-106) | `LayerUtility: ImageMaskScaleAs` | 3 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: Image Mask Scale As V2](#node-107) | `LayerUtility: ImageMaskScaleAsV2` | 4 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: Image Reel](#node-108) | `LayerUtility: ImageReel` | 7 / 3 | `Reel` |
| [LayerUtility: Image Reel Composit](#node-109) | `LayerUtility: ImageReelComposit` | 5 / 3 | `IMAGE` |
| [LayerUtility: ImageBlend](#node-110) | `LayerUtility: ImageBlend` | 5 / 1 | `IMAGE` |

<a name="node-101"></a>

### LayerUtility: GradientImage V2

Workflow ID `LayerUtility: GradientImage V2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: GradientImage V2 · wiring diagram](../docs-cn/art/node-101.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `size` | `COMBO` | Dropdown |
| Required | `custom_width` | `INT` | 4 to 99999 |
| Required | `custom_height` | `INT` | 4 to 99999 |
| Required | `angle` | `INT` | -360 to 360 |
| Required | `start_color` | `STRING` | Text |
| Required | `end_color` | `STRING` | Text |
| Optional | `size_as` | `*` | Wildcard |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-102"></a>

### LayerUtility: H/L Frequency Detail Restore

Workflow ID `LayerUtility: HLFrequencyDetailRestore` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: H/L Frequency Detail Restore · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `detail_image` | `IMAGE` | Image batch |
| Required | `keep_high_freq` | `INT` | 0 to 1023 |
| Required | `erase_low_freq` | `INT` | 0 to 1023 |
| Required | `mask_blur` | `INT` | 0 to 1023 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-103"></a>

### LayerUtility: IC Mask

Workflow ID `LayerUtility: ICMask` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: IC Mask · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `first_image` | `IMAGE` | Image batch |
| Required | `patch_mode` | `COMBO` | Dropdown |
| Required | `output_length` | `INT` | Integer |
| Required | `patch_color` | `COMBO` | Dropdown |
| Optional | `first_mask` | `MASK` | Mask |
| Optional | `second_image` | `IMAGE` | Image batch |
| Optional | `second_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `icmask_data` | `ICMASK_DATA` | — |

<a name="node-104"></a>

### LayerUtility: IC Mask Crop Back

Workflow ID `LayerUtility: ICMaskCropBack` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: IC Mask Crop Back · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `icmask_data` | `ICMASK_DATA` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-105"></a>

### LayerUtility: Image Composite Handle Mask

Workflow ID `LayerUtility: ImageCompositeHandleMask` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Image Composite Handle Mask · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `x_percent` | `FLOAT` | -999 to 999 |
| Required | `y_percent` | `FLOAT` | -999 to 999 |
| Required | `scale` | `FLOAT` | 0.001 to 10000.0 |
| Required | `rotate` | `FLOAT` | -360 to 360 |
| Required | `mirror` | `COMBO` | Dropdown |
| Required | `anti_aliasing` | `INT` | 0 to 8 |
| Required | `handle_detect` | `COMBO` | Dropdown |
| Required | `top_handle` | `FLOAT` | 0 to 5 |
| Required | `bottom_handle` | `FLOAT` | 0 to 5 |
| Required | `left_handle` | `FLOAT` | 0 to 5 |
| Required | `right_handle` | `FLOAT` | 0 to 5 |
| Required | `handle_mask_outradius` | `INT` | 8 to 9999 |
| Required | `top_reserve` | `INT` | -9999 to 9999 |
| Required | `bottom_reserve` | `INT` | -9999 to 9999 |
| Required | `left_reserve` | `INT` | -9999 to 9999 |
| Required | `right_reserve` | `INT` | -9999 to 9999 |
| Required | `round_to_multiple` | `COMBO` | Dropdown |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `layer_bbox_mask` | `MASK` | Mask |
| Output 4 | `handle_mask` | `MASK` | Mask |
| Output 5 | `handle_crop_box` | `BOX` | — |
| Output 6 | `handle_overrange` | `STRING` | Text |

<a name="node-106"></a>

### LayerUtility: Image Mask Scale As

Workflow ID `LayerUtility: ImageMaskScaleAs` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Image Mask Scale As · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scale_as` | `*` | Wildcard |
| Required | `fit` | `COMBO` | Dropdown |
| Required | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `original_size` | `BOX` | — |
| Output 4 | `widht` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |

<a name="node-107"></a>

### LayerUtility: Image Mask Scale As V2

Workflow ID `LayerUtility: ImageMaskScaleAsV2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Image Mask Scale As V2 · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scale_as` | `*` | Wildcard |
| Required | `fit` | `COMBO` | Dropdown |
| Required | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| Required | `background_color` | `STRING` | Text |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `original_size` | `BOX` | — |
| Output 4 | `widht` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |

<a name="node-108"></a>

### LayerUtility: Image Reel

Workflow ID `LayerUtility: ImageReel` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Image Reel · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image1` | `IMAGE` | Image batch |
| Required | `image1_text` | `STRING` | Text |
| Required | `image2_text` | `STRING` | Text |
| Required | `image3_text` | `STRING` | Text |
| Required | `image4_text` | `STRING` | Text |
| Required | `reel_height` | `INT` | 64 to 2048 |
| Required | `border` | `INT` | 8 to 512 |
| Optional | `image2` | `IMAGE` | Image batch |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image4` | `IMAGE` | Image batch |
| Output 1 | `reel` | `Reel` | — |

<a name="node-109"></a>

### LayerUtility: Image Reel Composit

Workflow ID `LayerUtility: ImageReelComposit` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Image Reel Composit · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `reel_1` | `Reel` | — |
| Required | `font_file` | `COMBO` | Dropdown |
| Required | `font_size` | `INT` | 4 to 1024 |
| Required | `border` | `INT` | 8 to 512 |
| Required | `color_theme` | `COMBO` | Dropdown |
| Optional | `reel_2` | `Reel` | — |
| Optional | `reel_3` | `Reel` | — |
| Optional | `reel_4` | `Reel` | — |
| Output 1 | `image1` | `IMAGE` | Image batch |

<a name="node-110"></a>

### LayerUtility: ImageBlend

Workflow ID `LayerUtility: ImageBlend` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageBlend · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
