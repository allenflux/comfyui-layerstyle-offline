# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerStyle: DropShadow](#node-71) | `LayerStyle: DropShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V2](#node-72) | `LayerStyle: DropShadow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V3](#node-73) | `LayerStyle: DropShadow V3` | 9 / 2 | `IMAGE` |
| [LayerStyle: Gradient Map](#node-74) | `LayerStyle: Gradient Map` | 6 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay](#node-75) | `LayerStyle: GradientOverlay` | 10 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay V2](#node-76) | `LayerStyle: GradientOverlay V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow](#node-77) | `LayerStyle: InnerGlow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow V2](#node-78) | `LayerStyle: InnerGlow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow](#node-79) | `LayerStyle: InnerShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow V2](#node-80) | `LayerStyle: InnerShadow V2` | 10 / 1 | `IMAGE` |

<a name="node-71"></a>

### LayerStyle: DropShadow

工作流标识 `LayerStyle: DropShadow`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  DropShadow"]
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
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-72"></a>

### LayerStyle: DropShadow V2

工作流标识 `LayerStyle: DropShadow V2`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  DropShadow V2"]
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
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-73"></a>

### LayerStyle: DropShadow V3

工作流标识 `LayerStyle: DropShadow V3`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  DropShadow V3"]
    A["layer_image · IMAGE<br/>invert_mask · BOOLEAN<br/>blend_mode · COMBO<br/>opacity · INT<br/>另有 5 项"] -->|必填| N
    B["background_image · IMAGE<br/>layer_mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 1000 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `background_image` | `IMAGE` | 图像批次 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-74"></a>

### LayerStyle: Gradient Map

工作流标识 `LayerStyle: Gradient Map`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  Gradient Map"]
    A["image · IMAGE<br/>start_color · STRING<br/>mid_color · STRING<br/>end_color · STRING<br/>另有 2 项"] -->|必填| N
    B["layer_mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>gradient · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `start_color` | `STRING` | 文本 |
| 必填 | `mid_color` | `STRING` | 文本 |
| 必填 | `end_color` | `STRING` | 文本 |
| 必填 | `mid_point` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `gradient` | `IMAGE` | 图像批次 |

<a name="node-75"></a>

### LayerStyle: GradientOverlay

工作流标识 `LayerStyle: GradientOverlay`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  GradientOverlay"]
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
| 必填 | `start_color` | `STRING` | 文本 |
| 必填 | `start_alpha` | `INT` | 0 ～ 255 |
| 必填 | `end_color` | `STRING` | 文本 |
| 必填 | `end_alpha` | `INT` | 0 ～ 255 |
| 必填 | `angle` | `INT` | -180 ～ 180 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-76"></a>

### LayerStyle: GradientOverlay V2

工作流标识 `LayerStyle: GradientOverlay V2`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  GradientOverlay V2"]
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
| 必填 | `start_color` | `STRING` | 文本 |
| 必填 | `start_alpha` | `INT` | 0 ～ 255 |
| 必填 | `end_color` | `STRING` | 文本 |
| 必填 | `end_alpha` | `INT` | 0 ～ 255 |
| 必填 | `angle` | `INT` | -180 ～ 180 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-77"></a>

### LayerStyle: InnerGlow

工作流标识 `LayerStyle: InnerGlow`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  InnerGlow"]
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

<a name="node-78"></a>

### LayerStyle: InnerGlow V2

工作流标识 `LayerStyle: InnerGlow V2`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  InnerGlow V2"]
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

<a name="node-79"></a>

### LayerStyle: InnerShadow

工作流标识 `LayerStyle: InnerShadow`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  InnerShadow"]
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
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-80"></a>

### LayerStyle: InnerShadow V2

工作流标识 `LayerStyle: InnerShadow V2`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  InnerShadow V2"]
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
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
