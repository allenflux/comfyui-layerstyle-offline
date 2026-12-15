# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: ImageScaleByAspectRatio](#node-121) | `LayerUtility: ImageScaleByAspectRatio` | 8 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageScaleByAspectRatio V2](#node-122) | `LayerUtility: ImageScaleByAspectRatio V2` | 9 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageScaleRestore](#node-123) | `LayerUtility: ImageScaleRestore` | 5 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageScaleRestore V2](#node-124) | `LayerUtility: ImageScaleRestore V2` | 5 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageShift](#node-125) | `LayerUtility: ImageShift` | 7 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: LayerImageTransform](#node-126) | `LayerUtility: LayerImageTransform` | 9 / 0 | `IMAGE` |
| [LayerUtility: LayerMaskTransform](#node-127) | `LayerUtility: LayerMaskTransform` | 9 / 0 | `MASK` |
| [LayerUtility: Load VQA Model](#node-128) | `LayerUtility: LoadVQAModel` | 3 / 0 | `VQA_MODEL` |
| [LayerUtility: Nano Banana Image Scale](#node-129) | `LayerUtility: NanoBananaImageScale` | 2 / 0 | `IMAGE` |
| [LayerUtility: Pad Image Batch to 8n+1](#node-130) | `LayerUtility: Pad Image Batch to 8n+1` | 3 / 0 | `IMAGE` · `INT` |

<a name="node-121"></a>

### LayerUtility: ImageScaleByAspectRatio

Workflow ID `LayerUtility: ImageScaleByAspectRatio` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageScaleByAspectRatio · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `proportional_width` | `INT` | 1 to 999 |
| Required | `proportional_height` | `INT` | 1 to 999 |
| Required | `fit` | `COMBO` | Dropdown |
| Required | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| Required | `round_to_multiple` | `COMBO` | Dropdown |
| Required | `scale_to_longest_side` | `BOOLEAN` | Boolean |
| Required | `longest_side` | `INT` | 4 to 999999 |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `original_size` | `BOX` | — |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |

<a name="node-122"></a>

### LayerUtility: ImageScaleByAspectRatio V2

Workflow ID `LayerUtility: ImageScaleByAspectRatio V2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageScaleByAspectRatio V2 · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `proportional_width` | `INT` | Integer |
| Required | `proportional_height` | `INT` | Integer |
| Required | `fit` | `COMBO` | Dropdown |
| Required | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| Required | `round_to_multiple` | `COMBO` | Dropdown |
| Required | `scale_to_side` | `COMBO` | Dropdown |
| Required | `scale_to_length` | `INT` | Integer |
| Required | `background_color` | `STRING` | Text |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `original_size` | `BOX` | — |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |

<a name="node-123"></a>

### LayerUtility: ImageScaleRestore

Workflow ID `LayerUtility: ImageScaleRestore` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageScaleRestore · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `scale` | `FLOAT` | 0.01 to 100 |
| Required | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| Required | `scale_by_longest_side` | `BOOLEAN` | Boolean |
| Required | `longest_side` | `INT` | 4 to 999999 |
| Optional | `mask` | `MASK` | Mask |
| Optional | `original_size` | `BOX` | — |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `original_size` | `BOX` | — |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |

<a name="node-124"></a>

### LayerUtility: ImageScaleRestore V2

Workflow ID `LayerUtility: ImageScaleRestore V2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageScaleRestore V2 · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `scale` | `FLOAT` | 0.01 to 100 |
| Required | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| Required | `scale_by` | `COMBO` | Dropdown |
| Required | `scale_by_length` | `INT` | 4 to 99999999 |
| Optional | `mask` | `MASK` | Mask |
| Optional | `original_size` | `BOX` | — |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `original_size` | `BOX` | — |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |

<a name="node-125"></a>

### LayerUtility: ImageShift

Workflow ID `LayerUtility: ImageShift` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: ImageShift · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `shift_x` | `INT` | -9999 to 9999 |
| Required | `shift_y` | `INT` | -9999 to 9999 |
| Required | `cyclic` | `BOOLEAN` | Boolean |
| Required | `background_color` | `STRING` | Text |
| Required | `border_mask_width` | `INT` | 0 to 999 |
| Required | `border_mask_blur` | `INT` | 0 to 999 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `border_mask` | `MASK` | Mask |

<a name="node-126"></a>

### LayerUtility: LayerImageTransform

Workflow ID `LayerUtility: LayerImageTransform` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: LayerImageTransform · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `x` | `INT` | -99999 to 99999 |
| Required | `y` | `INT` | -99999 to 99999 |
| Required | `mirror` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.01 to 100 |
| Required | `aspect_ratio` | `FLOAT` | 0.01 to 100 |
| Required | `rotate` | `FLOAT` | -999999 to 999999 |
| Required | `transform_method` | `COMBO` | Dropdown |
| Required | `anti_aliasing` | `INT` | 0 to 16 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-127"></a>

### LayerUtility: LayerMaskTransform

Workflow ID `LayerUtility: LayerMaskTransform` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: LayerMaskTransform · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `x` | `INT` | -99999 to 99999 |
| Required | `y` | `INT` | -99999 to 99999 |
| Required | `mirror` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.01 to 100 |
| Required | `aspect_ratio` | `FLOAT` | 0.01 to 100 |
| Required | `rotate` | `FLOAT` | -999999 to 999999 |
| Required | `transform_method` | `COMBO` | Dropdown |
| Required | `anti_aliasing` | `INT` | 0 to 16 |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-128"></a>

### LayerUtility: Load VQA Model

Workflow ID `LayerUtility: LoadVQAModel` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Load VQA Model · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | `fp16` / `fp32` |
| Required | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| Output 1 | `vqa_model` | `VQA_MODEL` | — |

<a name="node-129"></a>

### LayerUtility: Nano Banana Image Scale

Workflow ID `LayerUtility: NanoBananaImageScale` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Nano Banana Image Scale · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-130"></a>

### LayerUtility: Pad Image Batch to 8n+1

Workflow ID `LayerUtility: Pad Image Batch to 8n+1` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Pad Image Batch to 8n+1 · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `multiplier` | `INT` | 1 to 999 |
| Required | `remainder` | `INT` | 0 to 999 |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `original_batch_length` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
