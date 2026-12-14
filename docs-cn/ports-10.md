# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `LayerUtility: CropByMask`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  CropByMask"]
    A["image · IMAGE<br/>mask_for_crop · MASK<br/>invert_mask · BOOLEAN<br/>detect · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["croped_image · IMAGE<br/>croped_mask · MASK<br/>crop_box · BOX<br/>box_preview · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask_for_crop` | `MASK` | 遮罩 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `detect` | `COMBO` | 下拉选项 |
| 必填 | `top_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `bottom_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `left_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `right_reserve` | `INT` | -9999 ～ 9999 |
| 输出 1 | `croped_image` | `IMAGE` | 图像批次 |
| 输出 2 | `croped_mask` | `MASK` | 遮罩 |
| 输出 3 | `crop_box` | `BOX` | — |
| 输出 4 | `box_preview` | `IMAGE` | 图像批次 |

<a name="node-92"></a>

### LayerUtility: CropByMask V2

工作流标识 `LayerUtility: CropByMask V2`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  CropByMask V2"]
    A["image · IMAGE<br/>mask · MASK<br/>invert_mask · BOOLEAN<br/>detect · COMBO<br/>另有 5 项"] -->|必填| N
    B["crop_box · BOX"] -->|可选| N
    N -->|输出| Z["croped_image · IMAGE<br/>croped_mask · MASK<br/>crop_box · BOX<br/>box_preview · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `detect` | `COMBO` | 下拉选项 |
| 必填 | `top_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `bottom_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `left_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `right_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `round_to_multiple` | `COMBO` | 下拉选项 |
| 可选 | `crop_box` | `BOX` | — |
| 输出 1 | `croped_image` | `IMAGE` | 图像批次 |
| 输出 2 | `croped_mask` | `MASK` | 遮罩 |
| 输出 3 | `crop_box` | `BOX` | — |
| 输出 4 | `box_preview` | `IMAGE` | 图像批次 |

<a name="node-93"></a>

### LayerUtility: CropByMask V3

工作流标识 `LayerUtility: CropByMask V3`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  CropByMask V3"]
    A["image · IMAGE<br/>mask · MASK<br/>invert_mask · BOOLEAN<br/>detect · COMBO<br/>另有 5 项"] -->|必填| N
    B["crop_box · BOX"] -->|可选| N
    N -->|输出| Z["croped_image · IMAGE<br/>croped_mask · MASK<br/>crop_box · BOX<br/>box_preview · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `detect` | `COMBO` | 下拉选项 |
| 必填 | `top_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `bottom_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `left_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `right_reserve` | `INT` | -9999 ～ 9999 |
| 必填 | `round_to_multiple` | `COMBO` | 下拉选项 |
| 可选 | `crop_box` | `BOX` | — |
| 输出 1 | `croped_image` | `IMAGE` | 图像批次 |
| 输出 2 | `croped_mask` | `MASK` | 遮罩 |
| 输出 3 | `crop_box` | `BOX` | — |
| 输出 4 | `box_preview` | `IMAGE` | 图像批次 |

<a name="node-94"></a>

### LayerUtility: ExtendCanvas

工作流标识 `LayerUtility: ExtendCanvas`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ExtendCanvas"]
    A["image · IMAGE<br/>invert_mask · BOOLEAN<br/>top · INT<br/>bottom · INT<br/>另有 3 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `top` | `INT` | 0 ～ 99999 |
| 必填 | `bottom` | `INT` | 0 ～ 99999 |
| 必填 | `left` | `INT` | 0 ～ 99999 |
| 必填 | `right` | `INT` | 0 ～ 99999 |
| 必填 | `color` | `COLOR` | — |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-95"></a>

### LayerUtility: ExtendCanvas V2

工作流标识 `LayerUtility: ExtendCanvasV2`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ExtendCanvas V2"]
    A["image · IMAGE<br/>invert_mask · BOOLEAN<br/>top · INT<br/>bottom · INT<br/>另有 3 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `top` | `INT` | -99999 ～ 99999 |
| 必填 | `bottom` | `INT` | -99999 ～ 99999 |
| 必填 | `left` | `INT` | -99999 ～ 99999 |
| 必填 | `right` | `INT` | -99999 ～ 99999 |
| 必填 | `color` | `STRING` | 文本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-96"></a>

### LayerUtility: Flux Kontext Image Scale

工作流标识 `LayerUtility: FluxKontextImageScale`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Flux Kontext Image Scale"]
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

<a name="node-97"></a>

### LayerUtility: Get Main Colors

工作流标识 `LayerUtility: GetMainColors`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Get Main Colors"]
    A["image · IMAGE<br/>k_means_algorithm · COMBO"] -->|必填| N
    N -->|输出| Z["preview_image · IMAGE<br/>color_1 · STRING<br/>color_2 · STRING<br/>color_3 · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `k_means_algorithm` | `COMBO` | 下拉选项 |
| 输出 1 | `preview_image` | `IMAGE` | 图像批次 |
| 输出 2 | `color_1` | `STRING` | 文本 |
| 输出 3 | `color_2` | `STRING` | 文本 |
| 输出 4 | `color_3` | `STRING` | 文本 |
| 输出 5 | `color_4` | `STRING` | 文本 |
| 输出 6 | `color_5` | `STRING` | 文本 |

<a name="node-98"></a>

### LayerUtility: Get Main Colors V2

工作流标识 `LayerUtility: GetMainColorsV2`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Get Main Colors V2"]
    A["image · IMAGE<br/>k_means_algorithm · COMBO"] -->|必填| N
    N -->|输出| Z["preview_image · IMAGE<br/>color_1 · STRING<br/>color_2 · STRING<br/>color_3 · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `k_means_algorithm` | `COMBO` | 下拉选项 |
| 输出 1 | `preview_image` | `IMAGE` | 图像批次 |
| 输出 2 | `color_1` | `STRING` | 文本 |
| 输出 3 | `color_2` | `STRING` | 文本 |
| 输出 4 | `color_3` | `STRING` | 文本 |
| 输出 5 | `color_4` | `STRING` | 文本 |
| 输出 6 | `color_5` | `STRING` | 文本 |

<a name="node-99"></a>

### LayerUtility: GetImageSize

工作流标识 `LayerUtility: GetImageSize`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  GetImageSize"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["width · INT<br/>height · INT<br/>original_size · BOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `width` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |
| 输出 3 | `original_size` | `BOX` | — |

<a name="node-100"></a>

### LayerUtility: GradientImage

工作流标识 `LayerUtility: GradientImage`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  GradientImage"]
    A["width · INT<br/>height · INT<br/>angle · INT<br/>start_color · STRING<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 4 ～ 99999 |
| 必填 | `height` | `INT` | 4 ～ 99999 |
| 必填 | `angle` | `INT` | -360 ～ 360 |
| 必填 | `start_color` | `STRING` | 文本 |
| 必填 | `end_color` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
