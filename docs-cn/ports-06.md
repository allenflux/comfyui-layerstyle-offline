# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `LayerMask: MaskGradient`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskGradient"]
    A["mask · MASK<br/>invert_mask · BOOLEAN<br/>gradient_side · COMBO<br/>gradient_scale · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `gradient_side` | `COMBO` | 下拉选项 |
| 必填 | `gradient_scale` | `INT` | 1 ～ 9999 |
| 必填 | `gradient_offset` | `INT` | -9999 ～ 9999 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-52"></a>

### LayerMask: MaskGrow

工作流标识 `LayerMask: MaskGrow`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskGrow"]
    A["mask · MASK<br/>invert_mask · BOOLEAN<br/>grow · INT<br/>blur · INT"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `grow` | `INT` | -999 ～ 999 |
| 必填 | `blur` | `INT` | 0 ～ 999 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-53"></a>

### LayerMask: MaskInvert

工作流标识 `LayerMask: MaskInvert`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskInvert"]
    A["mask · MASK"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-54"></a>

### LayerMask: MaskMotionBlur

工作流标识 `LayerMask: MaskMotionBlur`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskMotionBlur"]
    A["mask · MASK<br/>invert_mask · BOOLEAN<br/>blur · INT<br/>angle · FLOAT"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blur` | `INT` | 1 ～ 9999 |
| 必填 | `angle` | `FLOAT` | -360 ～ 360 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-55"></a>

### LayerMask: MaskPreview

工作流标识 `LayerMask: MaskPreview`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskPreview"]
    A["mask · MASK"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-56"></a>

### LayerMask: MaskStroke

工作流标识 `LayerMask: MaskStroke`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  MaskStroke"]
    A["mask · MASK<br/>invert_mask · BOOLEAN<br/>stroke_grow · INT<br/>stroke_width · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `stroke_grow` | `INT` | -999 ～ 999 |
| 必填 | `stroke_width` | `INT` | 0 ～ 999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-57"></a>

### LayerMask: PixelSpread

工作流标识 `LayerMask: PixelSpread`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  PixelSpread"]
    A["image · IMAGE<br/>invert_mask · BOOLEAN<br/>mask_grow · INT"] -->|必填| N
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
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `mask_grow` | `INT` | -999 ～ 999 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-58"></a>

### LayerMask: RemBgUltra

工作流标识 `LayerMask: RemBgUltra`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  RemBgUltra"]
    A["image · IMAGE<br/>detail_range · INT<br/>black_point · FLOAT<br/>white_point · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `detail_range` | `INT` | 1 ～ 256 |
| 必填 | `black_point` | `FLOAT` | 0.01 ～ 0.98 |
| 必填 | `white_point` | `FLOAT` | 0.02 ～ 0.99 |
| 必填 | `process_detail` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-59"></a>

### LayerMask: RmBgUltra V2

工作流标识 `LayerMask: RmBgUltra V2`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  RmBgUltra V2"]
    A["image · IMAGE<br/>detail_method · COMBO<br/>detail_erode · INT<br/>detail_dilate · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `detail_method` | `COMBO` | 下拉选项 |
| 必填 | `detail_erode` | `INT` | 1 ～ 255 |
| 必填 | `detail_dilate` | `INT` | 1 ～ 255 |
| 必填 | `black_point` | `FLOAT` | 0.01 ～ 0.98 |
| 必填 | `white_point` | `FLOAT` | 0.02 ～ 0.99 |
| 必填 | `process_detail` | `BOOLEAN` | 布尔值 |
| 必填 | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| 必填 | `max_megapixels` | `FLOAT` | 1 ～ 999 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-60"></a>

### LayerMask: Segformer B2 Clothes Ultra

工作流标识 `LayerMask: SegformerB2ClothesUltra`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Segformer B2 Clothes Ultra"]
    A["image · IMAGE<br/>face · BOOLEAN<br/>hair · BOOLEAN<br/>hat · BOOLEAN<br/>另有 21 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `face` | `BOOLEAN` | 布尔值 |
| 必填 | `hair` | `BOOLEAN` | 布尔值 |
| 必填 | `hat` | `BOOLEAN` | 布尔值 |
| 必填 | `sunglass` | `BOOLEAN` | 布尔值 |
| 必填 | `left_arm` | `BOOLEAN` | 布尔值 |
| 必填 | `right_arm` | `BOOLEAN` | 布尔值 |
| 必填 | `left_leg` | `BOOLEAN` | 布尔值 |
| 必填 | `right_leg` | `BOOLEAN` | 布尔值 |
| 必填 | `upper_clothes` | `BOOLEAN` | 布尔值 |
| 必填 | `skirt` | `BOOLEAN` | 布尔值 |
| 必填 | `pants` | `BOOLEAN` | 布尔值 |
| 必填 | `dress` | `BOOLEAN` | 布尔值 |
| 必填 | `belt` | `BOOLEAN` | 布尔值 |
| 必填 | `shoe` | `BOOLEAN` | 布尔值 |
| 必填 | `bag` | `BOOLEAN` | 布尔值 |
| 必填 | `scarf` | `BOOLEAN` | 布尔值 |
| 必填 | `detail_method` | `COMBO` | 下拉选项 |
| 必填 | `detail_erode` | `INT` | 1 ～ 255 |
| 必填 | `detail_dilate` | `INT` | 1 ～ 255 |
| 必填 | `black_point` | `FLOAT` | 0.01 ～ 0.98 |
| 必填 | `white_point` | `FLOAT` | 0.02 ～ 0.99 |
| 必填 | `process_detail` | `BOOLEAN` | 布尔值 |
| 必填 | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| 必填 | `max_megapixels` | `FLOAT` | 1 ～ 999 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
