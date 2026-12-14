# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerStyle: OuterGlow](#node-81) | `LayerStyle: OuterGlow` | 10 / 1 | `IMAGE` |
| [LayerStyle: OuterGlow V2](#node-82) | `LayerStyle: OuterGlow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: Stroke](#node-83) | `LayerStyle: Stroke` | 9 / 1 | `IMAGE` |
| [LayerStyle: Stroke V2](#node-84) | `LayerStyle: Stroke V2` | 9 / 1 | `IMAGE` |
| [LayerUtility: Check Mask](#node-85) | `LayerUtility: CheckMask` | 3 / 0 | `BOOLEAN` |
| [LayerUtility: Check Mask V2](#node-86) | `LayerUtility: CheckMaskV2` | 4 / 0 | `BOOLEAN` |
| [LayerUtility: ColorImage](#node-87) | `LayerUtility: ColorImage` | 3 / 0 | `IMAGE` |
| [LayerUtility: ColorImage V2](#node-88) | `LayerUtility: ColorImage V2` | 4 / 1 | `IMAGE` |
| [LayerUtility: ColorPicker](#node-89) | `LayerUtility: ColorPicker` | 2 / 0 | `STRING` |
| [LayerUtility: CropBoxResolve](#node-90) | `LayerUtility: CropBoxResolve` | 1 / 0 | `INT` |

<a name="node-81"></a>

### LayerStyle: OuterGlow

工作流标识 `LayerStyle: OuterGlow`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  OuterGlow"]
    A["background_image · IMAGE<br/>layer_image · IMAGE<br/>invert_mask · BOOLEAN<br/>blend_mode · COMBO<br/>另有 6 项"] -->|必填| N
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
| 必填 | `brightness` | `INT` | 2 ～ 20 |
| 必填 | `glow_range` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 9999 |
| 必填 | `light_color` | `STRING` | 文本 |
| 必填 | `glow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-82"></a>

### LayerStyle: OuterGlow V2

工作流标识 `LayerStyle: OuterGlow V2`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  OuterGlow V2"]
    A["background_image · IMAGE<br/>layer_image · IMAGE<br/>invert_mask · BOOLEAN<br/>blend_mode · COMBO<br/>另有 6 项"] -->|必填| N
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
| 必填 | `brightness` | `INT` | 2 ～ 20 |
| 必填 | `glow_range` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 9999 |
| 必填 | `light_color` | `STRING` | 文本 |
| 必填 | `glow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-83"></a>

### LayerStyle: Stroke

工作流标识 `LayerStyle: Stroke`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  Stroke"]
    A["background_image · IMAGE<br/>layer_image · IMAGE<br/>invert_mask · BOOLEAN<br/>blend_mode · COMBO<br/>另有 5 项"] -->|必填| N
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
| 必填 | `stroke_grow` | `INT` | -999 ～ 999 |
| 必填 | `stroke_width` | `INT` | 0 ～ 999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `stroke_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-84"></a>

### LayerStyle: Stroke V2

工作流标识 `LayerStyle: Stroke V2`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  Stroke V2"]
    A["background_image · IMAGE<br/>layer_image · IMAGE<br/>invert_mask · BOOLEAN<br/>blend_mode · COMBO<br/>另有 5 项"] -->|必填| N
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
| 必填 | `stroke_grow` | `INT` | -999 ～ 999 |
| 必填 | `stroke_width` | `INT` | 0 ～ 999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `stroke_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-85"></a>

### LayerUtility: Check Mask

工作流标识 `LayerUtility: CheckMask`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Check Mask"]
    A["mask · MASK<br/>white_point · INT<br/>area_percent · INT"] -->|必填| N
    N -->|输出| Z["bool · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `white_point` | `INT` | 1 ～ 254 |
| 必填 | `area_percent` | `INT` | 1 ～ 99 |
| 输出 1 | `bool` | `BOOLEAN` | 布尔值 |

<a name="node-86"></a>

### LayerUtility: Check Mask V2

工作流标识 `LayerUtility: CheckMaskV2`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  Check Mask V2"]
    A["mask · MASK<br/>method · COMBO<br/>white_point · INT<br/>area_percent · FLOAT"] -->|必填| N
    N -->|输出| Z["bool · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `method` | `COMBO` | `simple` / `detect_percent` |
| 必填 | `white_point` | `INT` | 1 ～ 254 |
| 必填 | `area_percent` | `FLOAT` | 0 ～ 100 |
| 输出 1 | `bool` | `BOOLEAN` | 布尔值 |

<a name="node-87"></a>

### LayerUtility: ColorImage

工作流标识 `LayerUtility: ColorImage`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ColorImage"]
    A["width · INT<br/>height · INT<br/>color · STRING"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 4 ～ 99999 |
| 必填 | `height` | `INT` | 4 ～ 99999 |
| 必填 | `color` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-88"></a>

### LayerUtility: ColorImage V2

工作流标识 `LayerUtility: ColorImage V2`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ColorImage V2"]
    A["size · COMBO<br/>custom_width · INT<br/>custom_height · INT<br/>color · STRING"] -->|必填| N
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
| 必填 | `color` | `STRING` | 文本 |
| 可选 | `size_as` | `*` | 通配类型 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-89"></a>

### LayerUtility: ColorPicker

工作流标识 `LayerUtility: ColorPicker`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  ColorPicker"]
    A["color · COLOR<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["value · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color` | `COLOR` | — |
| 必填 | `mode` | `COMBO` | `HEX` / `DEC` |
| 输出 1 | `value` | `STRING` | 文本 |

<a name="node-90"></a>

### LayerUtility: CropBoxResolve

工作流标识 `LayerUtility: CropBoxResolve`　·　菜单 `😺dzNodes/LayerUtility`

```mermaid
flowchart LR
    N["LayerUtility  CropBoxResolve"]
    A["crop_box · BOX"] -->|必填| N
    N -->|输出| Z["x · INT<br/>y · INT<br/>width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `crop_box` | `BOX` | — |
| 输出 1 | `x` | `INT` | 整数 |
| 输出 2 | `y` | `INT` | 整数 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
