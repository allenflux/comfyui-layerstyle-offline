# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `LayerMask: ImageToMask`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Image To Mask"]
    A["image · IMAGE<br/>channel · COMBO<br/>black_point · INT<br/>white_point · INT<br/>另有 2 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `channel` | `COMBO` | 下拉选项 |
| 必填 | `black_point` | `INT` | 0 ～ 255 |
| 必填 | `white_point` | `INT` | 0 ～ 255 |
| 必填 | `gray_point` | `FLOAT` | 0.01 ～ 9.99 |
| 必填 | `invert_output_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-42"></a>

### LayerMask: Load Segformer Model

工作流标识 `LayerMask: LoadSegformerModel`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Load Segformer Model"]
    A["model_name · COMBO<br/>device · COMBO"] -->|必填| N
    N -->|输出| Z["segfromer_model · LS_SEGFORMER_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| 输出 1 | `segfromer_model` | `LS_SEGFORMER_MODEL` | — |

<a name="node-43"></a>

### LayerMask: Mask Box Detect

工作流标识 `LayerMask: MaskBoxDetect`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Mask Box Detect"]
    A["mask · MASK<br/>detect · COMBO<br/>x_adjust · INT<br/>y_adjust · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["box_preview · IMAGE<br/>x_percent · FLOAT<br/>y_percent · FLOAT<br/>width · INT<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `detect` | `COMBO` | 下拉选项 |
| 必填 | `x_adjust` | `INT` | -9999 ～ 9999 |
| 必填 | `y_adjust` | `INT` | -9999 ～ 9999 |
| 必填 | `scale_adjust` | `FLOAT` | 0.01 ～ 100 |
| 输出 1 | `box_preview` | `IMAGE` | 图像批次 |
| 输出 2 | `x_percent` | `FLOAT` | 浮点数 |
| 输出 3 | `y_percent` | `FLOAT` | 浮点数 |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |
| 输出 6 | `x` | `INT` | 整数 |
| 输出 7 | `y` | `INT` | 整数 |
| 输出 8 | `crop_box` | `BOX` | — |

<a name="node-44"></a>

### LayerMask: Mask Box Extend

工作流标识 `LayerMask: MaskBoxExtend`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Mask Box Extend"]
    A["mask · MASK<br/>crop_box · BOX<br/>top_extend · FLOAT<br/>bottem_extend · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["mask · MASK<br/>x_percent · FLOAT<br/>y_percent · FLOAT<br/>width · INT<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `crop_box` | `BOX` | — |
| 必填 | `top_extend` | `FLOAT` | -9999 ～ 9999 |
| 必填 | `bottem_extend` | `FLOAT` | -9999 ～ 9999 |
| 必填 | `left_extend` | `FLOAT` | -9999 ～ 9999 |
| 必填 | `right_extend` | `FLOAT` | -9999 ～ 9999 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `x_percent` | `FLOAT` | 浮点数 |
| 输出 3 | `y_percent` | `FLOAT` | 浮点数 |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |
| 输出 6 | `x` | `INT` | 整数 |
| 输出 7 | `y` | `INT` | 整数 |
| 输出 8 | `crop_box` | `BOX` | — |

<a name="node-45"></a>

### LayerMask: Mask by Color

工作流标识 `LayerMask: MaskByColor`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Mask by Color"]
    A["image · IMAGE<br/>color · COLOR<br/>color_in_HEX · STRING<br/>threshold · INT<br/>另有 3 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `color` | `COLOR` | — |
| 必填 | `color_in_HEX` | `STRING` | 文本 |
| 必填 | `threshold` | `INT` | 0 ～ 100 |
| 必填 | `fix_gap` | `INT` | 0 ～ 32 |
| 必填 | `fix_threshold` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-46"></a>

### LayerMask: Mask Grain

工作流标识 `LayerMask: MaskGrain`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Mask Grain"]
    A["mask · MASK<br/>grain · INT<br/>invert_mask · BOOLEAN"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `grain` | `INT` | 0 ～ 127 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-47"></a>

### LayerMask: MaskEdgeShrink

工作流标识 `LayerMask: MaskEdgeShrink`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskEdgeShrink"]
    A["mask · MASK<br/>invert_mask · BOOLEAN<br/>shrink_level · INT<br/>soft · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `shrink_level` | `INT` | 0 ～ 16 |
| 必填 | `soft` | `INT` | 0 ～ 64 |
| 必填 | `edge_shrink` | `INT` | 0 ～ 999 |
| 必填 | `edge_reserve` | `INT` | 0 ～ 100 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-48"></a>

### LayerMask: MaskEdgeUltraDetail

工作流标识 `LayerMask: MaskEdgeUltraDetail`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskEdgeUltraDetail"]
    A["image · IMAGE<br/>mask · MASK<br/>method · COMBO<br/>mask_grow · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `method` | `COMBO` | `PyMatting` / `OpenCV-GuidedFilter` |
| 必填 | `mask_grow` | `INT` | -999 ～ 999 |
| 必填 | `fix_gap` | `INT` | 0 ～ 32 |
| 必填 | `fix_threshold` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `detail_range` | `INT` | 1 ～ 256 |
| 必填 | `black_point` | `FLOAT` | 0.01 ～ 0.98 |
| 必填 | `white_point` | `FLOAT` | 0.02 ～ 0.99 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-49"></a>

### LayerMask: MaskEdgeUltraDetail V2

工作流标识 `LayerMask: MaskEdgeUltraDetail V2`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskEdgeUltraDetail V2"]
    A["image · IMAGE<br/>mask · MASK<br/>method · COMBO<br/>mask_grow · INT<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `method` | `COMBO` | 下拉选项 |
| 必填 | `mask_grow` | `INT` | 0 ～ 256 |
| 必填 | `fix_gap` | `INT` | 0 ～ 32 |
| 必填 | `fix_threshold` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `edge_erode` | `INT` | 1 ～ 255 |
| 必填 | `edte_dilate` | `INT` | 1 ～ 255 |
| 必填 | `black_point` | `FLOAT` | 0.01 ～ 0.98 |
| 必填 | `white_point` | `FLOAT` | 0.02 ～ 0.99 |
| 必填 | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| 必填 | `max_megapixels` | `FLOAT` | 1 ～ 999 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-50"></a>

### LayerMask: MaskEdgeUltraDetail V3

工作流标识 `LayerMask: MaskEdgeUltraDetail V3`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskEdgeUltraDetail V3"]
    A["image · IMAGE<br/>mask · MASK<br/>method · COMBO<br/>mask_grow · INT<br/>另有 12 项"] -->|必填| N
    B["transparent_trimap · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `method` | `COMBO` | 下拉选项 |
| 必填 | `mask_grow` | `INT` | 0 ～ 256 |
| 必填 | `fix_gap` | `INT` | 0 ～ 32 |
| 必填 | `fix_threshold` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `mask_edge_erode` | `INT` | 1 ～ 512 |
| 必填 | `mask_edge_dilate` | `INT` | 1 ～ 512 |
| 必填 | `transparent_trimap_erode` | `INT` | 1 ～ 1024 |
| 必填 | `transparent_trimap_dilate` | `INT` | 1 ～ 1024 |
| 必填 | `trimap_blur` | `INT` | 1 ～ 512 |
| 必填 | `black_point` | `FLOAT` | 0.01 ～ 0.98 |
| 必填 | `white_point` | `FLOAT` | 0.02 ～ 0.99 |
| 必填 | `spread_mask_grow` | `INT` | -999 ～ 999 |
| 必填 | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| 必填 | `max_megapixels` | `FLOAT` | 1 ～ 999 |
| 可选 | `transparent_trimap` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
