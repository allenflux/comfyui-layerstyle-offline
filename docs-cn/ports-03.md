# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerUtility: Name To Color](#node-21) | `LayerUtility: NameToColor` | 7 / 1 | `IMAGE` · `STRING` |
| [LayerFilter: Add Grain](#node-22) | `LayerFilter: AddGrain` | 4 / 0 | `IMAGE` |
| [LayerFilter: ChannelShake](#node-23) | `LayerFilter: ChannelShake` | 4 / 0 | `IMAGE` |
| [LayerFilter: ColorMap](#node-24) | `LayerFilter: ColorMap` | 3 / 0 | `IMAGE` |
| [LayerFilter: Distort Displace](#node-25) | `LayerFilter: DistortDisplace` | 9 / 1 | `IMAGE` |
| [LayerFilter: Film](#node-26) | `LayerFilter: Film` | 13 / 1 | `IMAGE` |
| [LayerFilter: Film V2](#node-27) | `LayerFilter: FilmV2` | 14 / 1 | `IMAGE` |
| [LayerFilter: Gaussian Blur V2](#node-28) | `LayerFilter: GaussianBlurV2` | 2 / 0 | `IMAGE` |
| [LayerFilter: GaussianBlur](#node-29) | `LayerFilter: GaussianBlur` | 2 / 0 | `IMAGE` |
| [LayerFilter: HalfTone](#node-30) | `LayerFilter: HalfTone` | 7 / 1 | `IMAGE` |

<a name="node-21"></a>

### LayerUtility: Name To Color

工作流标识 `LayerUtility: NameToColor`　·　菜单 `😺dzNodes/LayerColor`

```mermaid
flowchart LR
    N["LayerUtility  Name To Color"]
    A["color_name · STRING<br/>palette · COMBO<br/>in_palette_only · BOOLEAN<br/>default_color · STRING<br/>另有 3 项"] -->|必填| N
    B["size_as · *"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>color · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color_name` | `STRING` | 文本 |
| 必填 | `palette` | `COMBO` | 下拉选项 |
| 必填 | `in_palette_only` | `BOOLEAN` | 布尔值 |
| 必填 | `default_color` | `STRING` | 文本 |
| 必填 | `size` | `COMBO` | 下拉选项 |
| 必填 | `custom_width` | `INT` | 4 ～ 99999 |
| 必填 | `custom_height` | `INT` | 4 ～ 99999 |
| 可选 | `size_as` | `*` | 通配类型 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `color` | `STRING` | 文本 |

<a name="node-22"></a>

### LayerFilter: Add Grain

工作流标识 `LayerFilter: AddGrain`　·　菜单 `😺dzNodes/LayerFilter`

```mermaid
flowchart LR
    N["LayerFilter  Add Grain"]
    A["image · IMAGE<br/>grain_power · FLOAT<br/>grain_scale · FLOAT<br/>grain_sat · FLOAT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `grain_power` | `FLOAT` | 0 ～ 1 |
| 必填 | `grain_scale` | `FLOAT` | 0.1 ～ 10 |
| 必填 | `grain_sat` | `FLOAT` | 0 ～ 1 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-23"></a>

### LayerFilter: ChannelShake

工作流标识 `LayerFilter: ChannelShake`　·　菜单 `😺dzNodes/LayerFilter`

```mermaid
flowchart LR
    N["LayerFilter  ChannelShake"]
    A["image · IMAGE<br/>distance · INT<br/>angle · FLOAT<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `distance` | `INT` | 1 ～ 999 |
| 必填 | `angle` | `FLOAT` | -360 ～ 360 |
| 必填 | `mode` | `COMBO` | `RGB` / `RBG` / `BGR` / `BRG` / `GBR` / `GRB` |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-24"></a>

### LayerFilter: ColorMap

工作流标识 `LayerFilter: ColorMap`　·　菜单 `😺dzNodes/LayerFilter`

```mermaid
flowchart LR
    N["LayerFilter  ColorMap"]
    A["image · IMAGE<br/>color_map · COMBO<br/>opacity · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `color_map` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-25"></a>

### LayerFilter: Distort Displace

工作流标识 `LayerFilter: DistortDisplace`　·　菜单 `😺dzNodes/LayerFilter`

```mermaid
flowchart LR
    N["LayerFilter  Distort Displace"]
    A["image · IMAGE<br/>material_image · IMAGE<br/>distort_strength · FLOAT<br/>smoothness · INT<br/>另有 5 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>displaced_material · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `material_image` | `IMAGE` | 图像批次 |
| 必填 | `distort_strength` | `FLOAT` | -999 ～ 999 |
| 必填 | `smoothness` | `INT` | 0 ～ 99 |
| 必填 | `anti_aliasing` | `INT` | 1 ～ 16 |
| 必填 | `shadow_blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `shadow_strength` | `INT` | 0 ～ 100 |
| 必填 | `highlight_blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `highlight_strength` | `INT` | 0 ～ 100 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `displaced_material` | `IMAGE` | 图像批次 |

<a name="node-26"></a>

### LayerFilter: Film

工作流标识 `LayerFilter: Film`　·　菜单 `😺dzNodes/LayerFilter`

```mermaid
flowchart LR
    N["LayerFilter  Film"]
    A["image · IMAGE<br/>center_x · FLOAT<br/>center_y · FLOAT<br/>saturation · FLOAT<br/>另有 9 项"] -->|必填| N
    B["depth_map · IMAGE"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `center_x` | `FLOAT` | 0 ～ 1 |
| 必填 | `center_y` | `FLOAT` | 0 ～ 1 |
| 必填 | `saturation` | `FLOAT` | 0.01 ～ 3 |
| 必填 | `vignette_intensity` | `FLOAT` | 0 ～ 1 |
| 必填 | `grain_power` | `FLOAT` | 0 ～ 1 |
| 必填 | `grain_scale` | `FLOAT` | 0.1 ～ 10 |
| 必填 | `grain_sat` | `FLOAT` | 0 ～ 1 |
| 必填 | `grain_shadows` | `FLOAT` | 0 ～ 1 |
| 必填 | `grain_highs` | `FLOAT` | 0 ～ 1 |
| 必填 | `blur_strength` | `INT` | 0 ～ 256 |
| 必填 | `blur_focus_spread` | `FLOAT` | 0.1 ～ 8 |
| 必填 | `focal_depth` | `FLOAT` | 0.0 ～ 1 |
| 可选 | `depth_map` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-27"></a>

### LayerFilter: Film V2

工作流标识 `LayerFilter: FilmV2`　·　菜单 `😺dzNodes/LayerFilter`

```mermaid
flowchart LR
    N["LayerFilter  Film V2"]
    A["image · IMAGE<br/>center_x · FLOAT<br/>center_y · FLOAT<br/>saturation · FLOAT<br/>另有 10 项"] -->|必填| N
    B["depth_map · IMAGE"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `center_x` | `FLOAT` | 0 ～ 1 |
| 必填 | `center_y` | `FLOAT` | 0 ～ 1 |
| 必填 | `saturation` | `FLOAT` | 0.01 ～ 3 |
| 必填 | `vignette_intensity` | `FLOAT` | 0 ～ 1 |
| 必填 | `grain_method` | `COMBO` | 下拉选项 |
| 必填 | `grain_power` | `FLOAT` | 0 ～ 1 |
| 必填 | `grain_scale` | `FLOAT` | 0.1 ～ 10 |
| 必填 | `grain_sat` | `FLOAT` | 0 ～ 1 |
| 必填 | `filmgrainer_shadows` | `FLOAT` | 0 ～ 1 |
| 必填 | `filmgrainer_highs` | `FLOAT` | 0 ～ 1 |
| 必填 | `blur_strength` | `INT` | 0 ～ 256 |
| 必填 | `blur_focus_spread` | `FLOAT` | 0.1 ～ 8 |
| 必填 | `focal_depth` | `FLOAT` | 0.0 ～ 1 |
| 可选 | `depth_map` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-28"></a>

### LayerFilter: Gaussian Blur V2

工作流标识 `LayerFilter: GaussianBlurV2`　·　菜单 `😺dzNodes/LayerFilter`

```mermaid
flowchart LR
    N["LayerFilter  Gaussian Blur V2"]
    A["image · IMAGE<br/>blur · FLOAT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `blur` | `FLOAT` | 0 ～ 1000 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-29"></a>

### LayerFilter: GaussianBlur

工作流标识 `LayerFilter: GaussianBlur`　·　菜单 `😺dzNodes/LayerFilter`

```mermaid
flowchart LR
    N["LayerFilter  GaussianBlur"]
    A["image · IMAGE<br/>blur · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `blur` | `INT` | 1 ～ 999 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-30"></a>

### LayerFilter: HalfTone

工作流标识 `LayerFilter: HalfTone`　·　菜单 `😺dzNodes/LayerFilter`

```mermaid
flowchart LR
    N["LayerFilter  HalfTone"]
    A["image · IMAGE<br/>dot_size · INT<br/>angle · FLOAT<br/>shape · COMBO<br/>另有 3 项"] -->|必填| N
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
| 必填 | `dot_size` | `INT` | 4 ～ 100 |
| 必填 | `angle` | `FLOAT` | -90 ～ 90 |
| 必填 | `shape` | `COMBO` | 下拉选项 |
| 必填 | `dot_color` | `STRING` | 文本 |
| 必填 | `background_color` | `STRING` | 文本 |
| 必填 | `anti_aliasing` | `INT` | 0 ～ 4 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
