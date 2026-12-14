# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerColor: AutoAdjust](#node-1) | `LayerColor: AutoAdjust` | 8 / 0 | `IMAGE` |
| [LayerColor: AutoAdjust V2](#node-2) | `LayerColor: AutoAdjustV2` | 9 / 1 | `IMAGE` |
| [LayerColor: AutoBrightness](#node-3) | `LayerColor: AutoBrightness` | 3 / 1 | `IMAGE` |
| [LayerColor: Brightness &amp; Contrast](#node-4) | `LayerColor: Brightness & Contrast` | 4 / 0 | `IMAGE` |
| [LayerColor: Brightness Contrast V2](#node-5) | `LayerColor: BrightnessContrastV2` | 4 / 0 | `IMAGE` |
| [LayerColor: Color of Shadow &amp; Highlight](#node-6) | `LayerColor: Color of Shadow & Highlight` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorAdapter](#node-7) | `LayerColor: ColorAdapter` | 3 / 0 | `IMAGE` |
| [LayerColor: ColorBalance](#node-8) | `LayerColor: ColorBalance` | 4 / 0 | `IMAGE` |
| [LayerColor: Colorof Shadow Highlight V2](#node-9) | `LayerColor: ColorofShadowHighlightV2` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorTemperature](#node-10) | `LayerColor: ColorTemperature` | 2 / 0 | `IMAGE` |

<a name="node-1"></a>

### LayerColor: AutoAdjust

工作流标识 `LayerColor: AutoAdjust`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  AutoAdjust"]
    A["image · IMAGE<br/>strength · INT<br/>brightness · INT<br/>contrast · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `INT` | 0 ～ 100 |
| 必填 | `brightness` | `INT` | -100 ～ 100 |
| 必填 | `contrast` | `INT` | -100 ～ 100 |
| 必填 | `saturation` | `INT` | -100 ～ 100 |
| 必填 | `red` | `INT` | -100 ～ 100 |
| 必填 | `green` | `INT` | -100 ～ 100 |
| 必填 | `blue` | `INT` | -100 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### LayerColor: AutoAdjust V2

工作流标识 `LayerColor: AutoAdjustV2`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  AutoAdjust V2"]
    A["image · IMAGE<br/>strength · INT<br/>brightness · INT<br/>contrast · INT<br/>另有 5 项"] -->|必填| N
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
| 必填 | `strength` | `INT` | 0 ～ 100 |
| 必填 | `brightness` | `INT` | -100 ～ 100 |
| 必填 | `contrast` | `INT` | -100 ～ 100 |
| 必填 | `saturation` | `INT` | -100 ～ 100 |
| 必填 | `red` | `INT` | -100 ～ 100 |
| 必填 | `green` | `INT` | -100 ～ 100 |
| 必填 | `blue` | `INT` | -100 ～ 100 |
| 必填 | `mode` | `COMBO` | `RGB` / `lum + sat` / `mono` / `luminance` / `saturation` |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### LayerColor: AutoBrightness

工作流标识 `LayerColor: AutoBrightness`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  AutoBrightness"]
    A["image · IMAGE<br/>strength · INT<br/>saturation · INT"] -->|必填| N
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
| 必填 | `strength` | `INT` | 0 ～ 100 |
| 必填 | `saturation` | `INT` | -255 ～ 255 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-4"></a>

### LayerColor: Brightness &amp; Contrast

工作流标识 `LayerColor: Brightness & Contrast`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  Brightness   Contrast"]
    A["image · IMAGE<br/>brightness · FLOAT<br/>contrast · FLOAT<br/>saturation · FLOAT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `contrast` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `saturation` | `FLOAT` | 0.0 ～ 3 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-5"></a>

### LayerColor: Brightness Contrast V2

工作流标识 `LayerColor: BrightnessContrastV2`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  Brightness Contrast V2"]
    A["image · IMAGE<br/>brightness · FLOAT<br/>contrast · FLOAT<br/>saturation · FLOAT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `contrast` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `saturation` | `FLOAT` | 0.0 ～ 3 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-6"></a>

### LayerColor: Color of Shadow &amp; Highlight

工作流标识 `LayerColor: Color of Shadow & Highlight`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  Color of Shadow   Highlight"]
    A["image · IMAGE<br/>shadow_brightness · FLOAT<br/>shadow_saturation · FLOAT<br/>shadow_hue · INT<br/>另有 7 项"] -->|必填| N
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
| 必填 | `shadow_brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `shadow_saturation` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `shadow_hue` | `INT` | -255 ～ 255 |
| 必填 | `shadow_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `shadow_range` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `highlight_brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `highlight_saturation` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `highlight_hue` | `INT` | -255 ～ 255 |
| 必填 | `highlight_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `highlight_range` | `FLOAT` | 0.01 ～ 0.99 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-7"></a>

### LayerColor: ColorAdapter

工作流标识 `LayerColor: ColorAdapter`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  ColorAdapter"]
    A["image · IMAGE<br/>color_ref_image · IMAGE<br/>opacity · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `color_ref_image` | `IMAGE` | 图像批次 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-8"></a>

### LayerColor: ColorBalance

工作流标识 `LayerColor: ColorBalance`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  ColorBalance"]
    A["image · IMAGE<br/>cyan_red · FLOAT<br/>magenta_green · FLOAT<br/>yellow_blue · FLOAT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `cyan_red` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `magenta_green` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `yellow_blue` | `FLOAT` | -1.0 ～ 1.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-9"></a>

### LayerColor: Colorof Shadow Highlight V2

工作流标识 `LayerColor: ColorofShadowHighlightV2`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  Colorof Shadow Highlight V2"]
    A["image · IMAGE<br/>shadow_brightness · FLOAT<br/>shadow_saturation · FLOAT<br/>shadow_hue · INT<br/>另有 7 项"] -->|必填| N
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
| 必填 | `shadow_brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `shadow_saturation` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `shadow_hue` | `INT` | -255 ～ 255 |
| 必填 | `shadow_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `shadow_range` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `highlight_brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `highlight_saturation` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `highlight_hue` | `INT` | -255 ～ 255 |
| 必填 | `highlight_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `highlight_range` | `FLOAT` | 0.01 ～ 0.99 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-10"></a>

### LayerColor: ColorTemperature

工作流标识 `LayerColor: ColorTemperature`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerColor  ColorTemperature"]
    A["image · IMAGE<br/>temperature · FLOAT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `temperature` | `FLOAT` | -100 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.MD#catalog)　·　[下一页](ports-02.md)
