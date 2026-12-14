# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `LayerUtility: GradientImage V2`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  GradientImage V2"]
    A["size · COMBO<br/>custom_width · INT<br/>custom_height · INT<br/>angle · INT<br/>另有 2 项"] -->|必填| N
    B["size_as · *"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `size` | `COMBO` | 下拉选项 |
| 必填 | `custom_width` | `INT` | 4 ～ 99999 |
| 必填 | `custom_height` | `INT` | 4 ～ 99999 |
| 必填 | `angle` | `INT` | -360 ～ 360 |
| 必填 | `start_color` | `STRING` | 文本 |
| 必填 | `end_color` | `STRING` | 文本 |
| 可选 | `size_as` | `*` | 通配类型 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-102"></a>

### LayerUtility: H/L Frequency Detail Restore

工作流标识 `LayerUtility: HLFrequencyDetailRestore`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  H/L Frequency Detail Restore"]
    A["image · IMAGE<br/>detail_image · IMAGE<br/>keep_high_freq · INT<br/>erase_low_freq · INT<br/>另有 1 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `detail_image` | `IMAGE` | 图像批次 |
| 必填 | `keep_high_freq` | `INT` | 0 ～ 1023 |
| 必填 | `erase_low_freq` | `INT` | 0 ～ 1023 |
| 必填 | `mask_blur` | `INT` | 0 ～ 1023 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-103"></a>

### LayerUtility: IC Mask

工作流标识 `LayerUtility: ICMask`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  IC Mask"]
    A["first_image · IMAGE<br/>patch_mode · COMBO<br/>output_length · INT<br/>patch_color · COMBO"] -->|必填| N
    B["first_mask · MASK<br/>second_image · IMAGE<br/>second_mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>icmask_data · ICMASK_DATA"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `first_image` | `IMAGE` | 图像批次 |
| 必填 | `patch_mode` | `COMBO` | 下拉选项 |
| 必填 | `output_length` | `INT` | 整数 |
| 必填 | `patch_color` | `COMBO` | 下拉选项 |
| 可选 | `first_mask` | `MASK` | 遮罩 |
| 可选 | `second_image` | `IMAGE` | 图像批次 |
| 可选 | `second_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `icmask_data` | `ICMASK_DATA` | — |

<a name="node-104"></a>

### LayerUtility: IC Mask Crop Back

工作流标识 `LayerUtility: ICMaskCropBack`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  IC Mask Crop Back"]
    A["image · IMAGE<br/>icmask_data · ICMASK_DATA"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `icmask_data` | `ICMASK_DATA` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-105"></a>

### LayerUtility: Image Composite Handle Mask

工作流标识 `LayerUtility: ImageCompositeHandleMask`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Image Composite Handle Mask"]
    A["background_image · IMAGE<br/>layer_image · IMAGE<br/>invert_mask · BOOLEAN<br/>opacity · INT<br/>另有 17 项"] -->|必填| N
    B["layer_mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>layer_bbox_mask · MASK<br/>handle_mask · MASK<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `x_percent` | `FLOAT` | -999 ～ 999 |
| 必填 | `y_percent` | `FLOAT` | -999 ～ 999 |
| 必填 | `scale` | `FLOAT` | 0.001 ～ 10000.0 |
| 必填 | `rotate` | `FLOAT` | -360 ～ 360 |
| 必填 | `mirror` | `COMBO` | 下拉选项 |
| 必填 | `anti_aliasing` | `INT` | 0 ～ 8 |
| 必填 | `handle_detect` | `COMBO` | 下拉选项 |
| 必填 | `top_handle` | `FLOAT` | 0 ～ 5 |
| 必填 | `bottom_handle` | `FLOAT` | 0 ～ 5 |
| 必填 | `left_handle` | `FLOAT` | 0 ～ 5 |
| 必填 | `right_handle` | `FLOAT` | 0 ～ 5 |
| 必填 | `handle_mask_outradius` | `INT` | 8 ～ 9999 |
| 必填 | `top_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `bottom_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `left_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `right_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `round_to_multiple` | `COMBO` | 下拉选项 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `layer_bbox_mask` | `MASK` | 遮罩 |
| 输出 4 | `handle_mask` | `MASK` | 遮罩 |
| 输出 5 | `handle_crop_box` | `BOX` | — |
| 输出 6 | `handle_overrange` | `STRING` | 文本 |

<a name="node-106"></a>

### LayerUtility: Image Mask Scale As

工作流标识 `LayerUtility: ImageMaskScaleAs`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Image Mask Scale As"]
    A["scale_as · *<br/>fit · COMBO<br/>method · COMBO"] -->|必填| N
    B["image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>original_size · BOX<br/>widht · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scale_as` | `*` | 通配类型 |
| 必填 | `fit` | `COMBO` | 下拉选项 |
| 必填 | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `original_size` | `BOX` | — |
| 输出 4 | `widht` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |

<a name="node-107"></a>

### LayerUtility: Image Mask Scale As V2

工作流标识 `LayerUtility: ImageMaskScaleAsV2`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Image Mask Scale As V2"]
    A["scale_as · *<br/>fit · COMBO<br/>method · COMBO<br/>background_color · STRING"] -->|必填| N
    B["image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>original_size · BOX<br/>widht · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scale_as` | `*` | 通配类型 |
| 必填 | `fit` | `COMBO` | 下拉选项 |
| 必填 | `method` | `COMBO` | `lanczos` / `bicubic` / `hamming` / `bilinear` / `box` / `nearest` |
| 必填 | `background_color` | `STRING` | 文本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `original_size` | `BOX` | — |
| 输出 4 | `widht` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |

<a name="node-108"></a>

### LayerUtility: Image Reel

工作流标识 `LayerUtility: ImageReel`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Image Reel"]
    A["image1 · IMAGE<br/>image1_text · STRING<br/>image2_text · STRING<br/>image3_text · STRING<br/>另有 3 项"] -->|必填| N
    B["image2 · IMAGE<br/>image3 · IMAGE<br/>image4 · IMAGE"] -->|可选| N
    N -->|输出| Z["reel · Reel"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `IMAGE` | 图像批次 |
| 必填 | `image1_text` | `STRING` | 文本 |
| 必填 | `image2_text` | `STRING` | 文本 |
| 必填 | `image3_text` | `STRING` | 文本 |
| 必填 | `image4_text` | `STRING` | 文本 |
| 必填 | `reel_height` | `INT` | 64 ～ 2048 |
| 必填 | `border` | `INT` | 8 ～ 512 |
| 可选 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image4` | `IMAGE` | 图像批次 |
| 输出 1 | `reel` | `Reel` | — |

<a name="node-109"></a>

### LayerUtility: Image Reel Composit

工作流标识 `LayerUtility: ImageReelComposit`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Image Reel Composit"]
    A["reel_1 · Reel<br/>font_file · COMBO<br/>font_size · INT<br/>border · INT<br/>另有 1 项"] -->|必填| N
    B["reel_2 · Reel<br/>reel_3 · Reel<br/>reel_4 · Reel"] -->|可选| N
    N -->|输出| Z["image1 · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `reel_1` | `Reel` | — |
| 必填 | `font_file` | `COMBO` | 下拉选项 |
| 必填 | `font_size` | `INT` | 4 ～ 1024 |
| 必填 | `border` | `INT` | 8 ～ 512 |
| 必填 | `color_theme` | `COMBO` | 下拉选项 |
| 可选 | `reel_2` | `Reel` | — |
| 可选 | `reel_3` | `Reel` | — |
| 可选 | `reel_4` | `Reel` | — |
| 输出 1 | `image1` | `IMAGE` | 图像批次 |

<a name="node-110"></a>

### LayerUtility: ImageBlend

工作流标识 `LayerUtility: ImageBlend`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ImageBlend"]
    A["background_image · IMAGE<br/>layer_image · IMAGE<br/>invert_mask · BOOLEAN<br/>blend_mode · COMBO<br/>另有 1 项"] -->|必填| N
    B["layer_mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
