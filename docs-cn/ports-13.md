# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `LayerUtility: ImageScaleByAspectRatio`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ImageScaleByAspectRatio"]
    A["aspect_ratio · COMBO<br/>proportional_width · INT<br/>proportional_height · INT<br/>fit · COMBO<br/>另有 4 项"] -->|必填| N
    B["image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>original_size · BOX<br/>width · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `proportional_width` | `INT` | 1 ～ 999 |
| 必填 | `proportional_height` | `INT` | 1 ～ 999 |
| 必填 | `fit` | `COMBO` | 下拉选项 |
| 必填 | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| 必填 | `round_to_multiple` | `COMBO` | 下拉选项 |
| 必填 | `scale_to_longest_side` | `BOOLEAN` | 布尔值 |
| 必填 | `longest_side` | `INT` | 4 ～ 999999 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `original_size` | `BOX` | — |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |

<a name="node-122"></a>

### LayerUtility: ImageScaleByAspectRatio V2

工作流标识 `LayerUtility: ImageScaleByAspectRatio V2`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ImageScaleByAspectRatio V2"]
    A["aspect_ratio · COMBO<br/>proportional_width · INT<br/>proportional_height · INT<br/>fit · COMBO<br/>另有 5 项"] -->|必填| N
    B["image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>original_size · BOX<br/>width · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `proportional_width` | `INT` | 整数 |
| 必填 | `proportional_height` | `INT` | 整数 |
| 必填 | `fit` | `COMBO` | 下拉选项 |
| 必填 | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| 必填 | `round_to_multiple` | `COMBO` | 下拉选项 |
| 必填 | `scale_to_side` | `COMBO` | 下拉选项 |
| 必填 | `scale_to_length` | `INT` | 整数 |
| 必填 | `background_color` | `STRING` | 文本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `original_size` | `BOX` | — |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |

<a name="node-123"></a>

### LayerUtility: ImageScaleRestore

工作流标识 `LayerUtility: ImageScaleRestore`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ImageScaleRestore"]
    A["image · IMAGE<br/>scale · FLOAT<br/>method · COMBO<br/>scale_by_longest_side · BOOLEAN<br/>另有 1 项"] -->|必填| N
    B["mask · MASK<br/>original_size · BOX"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>original_size · BOX<br/>width · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| 必填 | `scale_by_longest_side` | `BOOLEAN` | 布尔值 |
| 必填 | `longest_side` | `INT` | 4 ～ 999999 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `original_size` | `BOX` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `original_size` | `BOX` | — |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |

<a name="node-124"></a>

### LayerUtility: ImageScaleRestore V2

工作流标识 `LayerUtility: ImageScaleRestore V2`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ImageScaleRestore V2"]
    A["image · IMAGE<br/>scale · FLOAT<br/>method · COMBO<br/>scale_by · COMBO<br/>另有 1 项"] -->|必填| N
    B["mask · MASK<br/>original_size · BOX"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>original_size · BOX<br/>width · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| 必填 | `scale_by` | `COMBO` | 下拉选项 |
| 必填 | `scale_by_length` | `INT` | 4 ～ 99999999 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `original_size` | `BOX` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `original_size` | `BOX` | — |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |

<a name="node-125"></a>

### LayerUtility: ImageShift

工作流标识 `LayerUtility: ImageShift`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ImageShift"]
    A["image · IMAGE<br/>shift_x · INT<br/>shift_y · INT<br/>cyclic · BOOLEAN<br/>另有 3 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>border_mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `shift_x` | `INT` | -9999 ～ 9999 |
| 必填 | `shift_y` | `INT` | -9999 ～ 9999 |
| 必填 | `cyclic` | `BOOLEAN` | 布尔值 |
| 必填 | `background_color` | `STRING` | 文本 |
| 必填 | `border_mask_width` | `INT` | 0 ～ 999 |
| 必填 | `border_mask_blur` | `INT` | 0 ～ 999 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `border_mask` | `MASK` | 遮罩 |

<a name="node-126"></a>

### LayerUtility: LayerImageTransform

工作流标识 `LayerUtility: LayerImageTransform`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  LayerImageTransform"]
    A["image · IMAGE<br/>x · INT<br/>y · INT<br/>mirror · COMBO<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `x` | `INT` | -99999 ～ 99999 |
| 必填 | `y` | `INT` | -99999 ～ 99999 |
| 必填 | `mirror` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `aspect_ratio` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `rotate` | `FLOAT` | -999999 ～ 999999 |
| 必填 | `transform_method` | `COMBO` | 下拉选项 |
| 必填 | `anti_aliasing` | `INT` | 0 ～ 16 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-127"></a>

### LayerUtility: LayerMaskTransform

工作流标识 `LayerUtility: LayerMaskTransform`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  LayerMaskTransform"]
    A["mask · MASK<br/>x · INT<br/>y · INT<br/>mirror · COMBO<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `x` | `INT` | -99999 ～ 99999 |
| 必填 | `y` | `INT` | -99999 ～ 99999 |
| 必填 | `mirror` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `aspect_ratio` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `rotate` | `FLOAT` | -999999 ～ 999999 |
| 必填 | `transform_method` | `COMBO` | 下拉选项 |
| 必填 | `anti_aliasing` | `INT` | 0 ～ 16 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-128"></a>

### LayerUtility: Load VQA Model

工作流标识 `LayerUtility: LoadVQAModel`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Load VQA Model"]
    A["model · COMBO<br/>precision · COMBO<br/>device · COMBO"] -->|必填| N
    N -->|输出| Z["vqa_model · VQA_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | `fp16` / `fp32` |
| 必填 | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| 输出 1 | `vqa_model` | `VQA_MODEL` | — |

<a name="node-129"></a>

### LayerUtility: Nano Banana Image Scale

工作流标识 `LayerUtility: NanoBananaImageScale`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Nano Banana Image Scale"]
    A["image · IMAGE<br/>method · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-130"></a>

### LayerUtility: Pad Image Batch to 8n+1

工作流标识 `LayerUtility: Pad Image Batch to 8n+1`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Pad Image Batch to 8n+1"]
    A["images · IMAGE<br/>multiplier · INT<br/>remainder · INT"] -->|必填| N
    N -->|输出| Z["images · IMAGE<br/>original_batch_length · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `multiplier` | `INT` | 1 ～ 999 |
| 必填 | `remainder` | `INT` | 0 ～ 999 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `original_batch_length` | `INT` | 整数 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
