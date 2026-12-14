# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerMask: Segformer Clothes Pipeline](#node-61) | `LayerMask: SegformerClothesPipelineLoader` | 18 / 0 | `SegPipeline` |
| [LayerMask: Segformer Clothes Setting](#node-62) | `LayerMask: SegformerClothesSetting` | 17 / 0 | `LS_SEGFORMER_SETTING` |
| [LayerMask: Segformer Fashion Pipeline](#node-63) | `LayerMask: SegformerFashionPipelineLoader` | 47 / 0 | `SegPipeline` |
| [LayerMask: Segformer Fashion Setting](#node-64) | `LayerMask: SegformerFashionSetting` | 46 / 0 | `LS_SEGFORMER_SETTING` |
| [LayerMask: Segformer Ultra V2](#node-65) | `LayerMask: SegformerUltraV2` | 10 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Segformer Ultra V3](#node-66) | `LayerMask: SegformerUltraV3` | 10 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Shadow &amp; Highlight Mask](#node-67) | `LayerMask: Shadow & Highlight Mask` | 5 / 1 | `MASK` |
| [LayerMask: Shadow Highlight Mask V2](#node-68) | `LayerMask: ShadowHighlightMaskV2` | 5 / 1 | `MASK` |
| [LayerStyle: ColorOverlay](#node-69) | `LayerStyle: ColorOverlay` | 6 / 1 | `IMAGE` |
| [LayerStyle: ColorOverlay V2](#node-70) | `LayerStyle: ColorOverlay V2` | 6 / 1 | `IMAGE` |

<a name="node-61"></a>

### LayerMask: Segformer Clothes Pipeline

工作流标识 `LayerMask: SegformerClothesPipelineLoader`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Segformer Clothes Pipeline"]
    A["model · COMBO<br/>face · BOOLEAN<br/>hair · BOOLEAN<br/>hat · BOOLEAN<br/>另有 14 项"] -->|必填| N
    N -->|输出| Z["segformer_pipeline · SegPipeline"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `face` | `BOOLEAN` | 布尔值 |
| 必填 | `hair` | `BOOLEAN` | 布尔值 |
| 必填 | `hat` | `BOOLEAN` | 布尔值 |
| 必填 | `sunglass` | `BOOLEAN` | 布尔值 |
| 必填 | `left_arm` | `BOOLEAN` | 布尔值 |
| 必填 | `right_arm` | `BOOLEAN` | 布尔值 |
| 必填 | `left_leg` | `BOOLEAN` | 布尔值 |
| 必填 | `right_leg` | `BOOLEAN` | 布尔值 |
| 必填 | `left_shoe` | `BOOLEAN` | 布尔值 |
| 必填 | `right_shoe` | `BOOLEAN` | 布尔值 |
| 必填 | `upper_clothes` | `BOOLEAN` | 布尔值 |
| 必填 | `skirt` | `BOOLEAN` | 布尔值 |
| 必填 | `pants` | `BOOLEAN` | 布尔值 |
| 必填 | `dress` | `BOOLEAN` | 布尔值 |
| 必填 | `belt` | `BOOLEAN` | 布尔值 |
| 必填 | `bag` | `BOOLEAN` | 布尔值 |
| 必填 | `scarf` | `BOOLEAN` | 布尔值 |
| 输出 1 | `segformer_pipeline` | `SegPipeline` | — |

<a name="node-62"></a>

### LayerMask: Segformer Clothes Setting

工作流标识 `LayerMask: SegformerClothesSetting`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Segformer Clothes Setting"]
    A["face · BOOLEAN<br/>hair · BOOLEAN<br/>hat · BOOLEAN<br/>sunglass · BOOLEAN<br/>另有 13 项"] -->|必填| N
    N -->|输出| Z["segformer_clothes_setting · LS_SEGFORMER_SETTING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `face` | `BOOLEAN` | 布尔值 |
| 必填 | `hair` | `BOOLEAN` | 布尔值 |
| 必填 | `hat` | `BOOLEAN` | 布尔值 |
| 必填 | `sunglass` | `BOOLEAN` | 布尔值 |
| 必填 | `left_arm` | `BOOLEAN` | 布尔值 |
| 必填 | `right_arm` | `BOOLEAN` | 布尔值 |
| 必填 | `left_leg` | `BOOLEAN` | 布尔值 |
| 必填 | `right_leg` | `BOOLEAN` | 布尔值 |
| 必填 | `left_shoe` | `BOOLEAN` | 布尔值 |
| 必填 | `right_shoe` | `BOOLEAN` | 布尔值 |
| 必填 | `upper_clothes` | `BOOLEAN` | 布尔值 |
| 必填 | `skirt` | `BOOLEAN` | 布尔值 |
| 必填 | `pants` | `BOOLEAN` | 布尔值 |
| 必填 | `dress` | `BOOLEAN` | 布尔值 |
| 必填 | `belt` | `BOOLEAN` | 布尔值 |
| 必填 | `bag` | `BOOLEAN` | 布尔值 |
| 必填 | `scarf` | `BOOLEAN` | 布尔值 |
| 输出 1 | `segformer_clothes_setting` | `LS_SEGFORMER_SETTING` | — |

<a name="node-63"></a>

### LayerMask: Segformer Fashion Pipeline

工作流标识 `LayerMask: SegformerFashionPipelineLoader`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Segformer Fashion Pipeline"]
    A["model · COMBO<br/>shirt · BOOLEAN<br/>top · BOOLEAN<br/>sweater · BOOLEAN<br/>另有 43 项"] -->|必填| N
    N -->|输出| Z["segformer_pipeline · SegPipeline"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `shirt` | `BOOLEAN` | 布尔值 |
| 必填 | `top` | `BOOLEAN` | 布尔值 |
| 必填 | `sweater` | `BOOLEAN` | 布尔值 |
| 必填 | `cardigan` | `BOOLEAN` | 布尔值 |
| 必填 | `jacket` | `BOOLEAN` | 布尔值 |
| 必填 | `vest` | `BOOLEAN` | 布尔值 |
| 必填 | `pants` | `BOOLEAN` | 布尔值 |
| 必填 | `shorts` | `BOOLEAN` | 布尔值 |
| 必填 | `skirt` | `BOOLEAN` | 布尔值 |
| 必填 | `coat` | `BOOLEAN` | 布尔值 |
| 必填 | `dress` | `BOOLEAN` | 布尔值 |
| 必填 | `jumpsuit` | `BOOLEAN` | 布尔值 |
| 必填 | `cape` | `BOOLEAN` | 布尔值 |
| 必填 | `glasses` | `BOOLEAN` | 布尔值 |
| 必填 | `hat` | `BOOLEAN` | 布尔值 |
| 必填 | `hairaccessory` | `BOOLEAN` | 布尔值 |
| 必填 | `tie` | `BOOLEAN` | 布尔值 |
| 必填 | `glove` | `BOOLEAN` | 布尔值 |
| 必填 | `watch` | `BOOLEAN` | 布尔值 |
| 必填 | `belt` | `BOOLEAN` | 布尔值 |
| 必填 | `legwarmer` | `BOOLEAN` | 布尔值 |
| 必填 | `tights` | `BOOLEAN` | 布尔值 |
| 必填 | `sock` | `BOOLEAN` | 布尔值 |
| 必填 | `shoe` | `BOOLEAN` | 布尔值 |
| 必填 | `bagwallet` | `BOOLEAN` | 布尔值 |
| 必填 | `scarf` | `BOOLEAN` | 布尔值 |
| 必填 | `umbrella` | `BOOLEAN` | 布尔值 |
| 必填 | `hood` | `BOOLEAN` | 布尔值 |
| 必填 | `collar` | `BOOLEAN` | 布尔值 |
| 必填 | `lapel` | `BOOLEAN` | 布尔值 |
| 必填 | `epaulette` | `BOOLEAN` | 布尔值 |
| 必填 | `sleeve` | `BOOLEAN` | 布尔值 |
| 必填 | `pocket` | `BOOLEAN` | 布尔值 |
| 必填 | `neckline` | `BOOLEAN` | 布尔值 |
| 必填 | `buckle` | `BOOLEAN` | 布尔值 |
| 必填 | `zipper` | `BOOLEAN` | 布尔值 |
| 必填 | `applique` | `BOOLEAN` | 布尔值 |
| 必填 | `bead` | `BOOLEAN` | 布尔值 |
| 必填 | `bow` | `BOOLEAN` | 布尔值 |
| 必填 | `flower` | `BOOLEAN` | 布尔值 |
| 必填 | `fringe` | `BOOLEAN` | 布尔值 |
| 必填 | `ribbon` | `BOOLEAN` | 布尔值 |
| 必填 | `rivet` | `BOOLEAN` | 布尔值 |
| 必填 | `ruffle` | `BOOLEAN` | 布尔值 |
| 必填 | `sequin` | `BOOLEAN` | 布尔值 |
| 必填 | `tassel` | `BOOLEAN` | 布尔值 |
| 输出 1 | `segformer_pipeline` | `SegPipeline` | — |

<a name="node-64"></a>

### LayerMask: Segformer Fashion Setting

工作流标识 `LayerMask: SegformerFashionSetting`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Segformer Fashion Setting"]
    A["shirt · BOOLEAN<br/>top · BOOLEAN<br/>sweater · BOOLEAN<br/>cardigan · BOOLEAN<br/>另有 42 项"] -->|必填| N
    N -->|输出| Z["segformer_fashion_setting · LS_SEGFORMER_SETTING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `shirt` | `BOOLEAN` | 布尔值 |
| 必填 | `top` | `BOOLEAN` | 布尔值 |
| 必填 | `sweater` | `BOOLEAN` | 布尔值 |
| 必填 | `cardigan` | `BOOLEAN` | 布尔值 |
| 必填 | `jacket` | `BOOLEAN` | 布尔值 |
| 必填 | `vest` | `BOOLEAN` | 布尔值 |
| 必填 | `pants` | `BOOLEAN` | 布尔值 |
| 必填 | `shorts` | `BOOLEAN` | 布尔值 |
| 必填 | `skirt` | `BOOLEAN` | 布尔值 |
| 必填 | `coat` | `BOOLEAN` | 布尔值 |
| 必填 | `dress` | `BOOLEAN` | 布尔值 |
| 必填 | `jumpsuit` | `BOOLEAN` | 布尔值 |
| 必填 | `cape` | `BOOLEAN` | 布尔值 |
| 必填 | `glasses` | `BOOLEAN` | 布尔值 |
| 必填 | `hat` | `BOOLEAN` | 布尔值 |
| 必填 | `hairaccessory` | `BOOLEAN` | 布尔值 |
| 必填 | `tie` | `BOOLEAN` | 布尔值 |
| 必填 | `glove` | `BOOLEAN` | 布尔值 |
| 必填 | `watch` | `BOOLEAN` | 布尔值 |
| 必填 | `belt` | `BOOLEAN` | 布尔值 |
| 必填 | `legwarmer` | `BOOLEAN` | 布尔值 |
| 必填 | `tights` | `BOOLEAN` | 布尔值 |
| 必填 | `sock` | `BOOLEAN` | 布尔值 |
| 必填 | `shoe` | `BOOLEAN` | 布尔值 |
| 必填 | `bagwallet` | `BOOLEAN` | 布尔值 |
| 必填 | `scarf` | `BOOLEAN` | 布尔值 |
| 必填 | `umbrella` | `BOOLEAN` | 布尔值 |
| 必填 | `hood` | `BOOLEAN` | 布尔值 |
| 必填 | `collar` | `BOOLEAN` | 布尔值 |
| 必填 | `lapel` | `BOOLEAN` | 布尔值 |
| 必填 | `epaulette` | `BOOLEAN` | 布尔值 |
| 必填 | `sleeve` | `BOOLEAN` | 布尔值 |
| 必填 | `pocket` | `BOOLEAN` | 布尔值 |
| 必填 | `neckline` | `BOOLEAN` | 布尔值 |
| 必填 | `buckle` | `BOOLEAN` | 布尔值 |
| 必填 | `zipper` | `BOOLEAN` | 布尔值 |
| 必填 | `applique` | `BOOLEAN` | 布尔值 |
| 必填 | `bead` | `BOOLEAN` | 布尔值 |
| 必填 | `bow` | `BOOLEAN` | 布尔值 |
| 必填 | `flower` | `BOOLEAN` | 布尔值 |
| 必填 | `fringe` | `BOOLEAN` | 布尔值 |
| 必填 | `ribbon` | `BOOLEAN` | 布尔值 |
| 必填 | `rivet` | `BOOLEAN` | 布尔值 |
| 必填 | `ruffle` | `BOOLEAN` | 布尔值 |
| 必填 | `sequin` | `BOOLEAN` | 布尔值 |
| 必填 | `tassel` | `BOOLEAN` | 布尔值 |
| 输出 1 | `segformer_fashion_setting` | `LS_SEGFORMER_SETTING` | — |

<a name="node-65"></a>

### LayerMask: Segformer Ultra V2

工作流标识 `LayerMask: SegformerUltraV2`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Segformer Ultra V2"]
    A["image · IMAGE<br/>segformer_pipeline · SegPipeline<br/>detail_method · COMBO<br/>detail_erode · INT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segformer_pipeline` | `SegPipeline` | — |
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

<a name="node-66"></a>

### LayerMask: Segformer Ultra V3

工作流标识 `LayerMask: SegformerUltraV3`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Segformer Ultra V3"]
    A["image · IMAGE<br/>segformer_model · LS_SEGFORMER_MODEL<br/>segformer_setting · LS_SEGFORMER_SETTING<br/>detail_method · COMBO<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segformer_model` | `LS_SEGFORMER_MODEL` | — |
| 必填 | `segformer_setting` | `LS_SEGFORMER_SETTING` | — |
| 必填 | `detail_method` | `COMBO` | 下拉选项 |
| 必填 | `detail_erode` | `INT` | 1 ～ 255 |
| 必填 | `detail_dilate` | `INT` | 1 ～ 255 |
| 必填 | `black_point` | `FLOAT` | 0.01 ～ 0.98 |
| 必填 | `white_point` | `FLOAT` | 0.02 ～ 0.99 |
| 必填 | `process_detail` | `BOOLEAN` | 布尔值 |
| 必填 | `max_megapixels` | `FLOAT` | 1 ～ 999 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-67"></a>

### LayerMask: Shadow &amp; Highlight Mask

工作流标识 `LayerMask: Shadow & Highlight Mask`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Shadow   Highlight Mask"]
    A["image · IMAGE<br/>shadow_level_offset · INT<br/>shadow_range · FLOAT<br/>highlight_level_offset · INT<br/>另有 1 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["shadow_mask · MASK<br/>highlight_mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `shadow_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `shadow_range` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `highlight_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `highlight_range` | `FLOAT` | 0.01 ～ 0.99 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `shadow_mask` | `MASK` | 遮罩 |
| 输出 2 | `highlight_mask` | `MASK` | 遮罩 |

<a name="node-68"></a>

### LayerMask: Shadow Highlight Mask V2

工作流标识 `LayerMask: ShadowHighlightMaskV2`　·　菜单 `😺dzNodes/LayerMask`

```mermaid
flowchart LR
    N["LayerMask  Shadow Highlight Mask V2"]
    A["image · IMAGE<br/>shadow_level_offset · INT<br/>shadow_range · FLOAT<br/>highlight_level_offset · INT<br/>另有 1 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["shadow_mask · MASK<br/>highlight_mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `shadow_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `shadow_range` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `highlight_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `highlight_range` | `FLOAT` | 0.01 ～ 0.99 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `shadow_mask` | `MASK` | 遮罩 |
| 输出 2 | `highlight_mask` | `MASK` | 遮罩 |

<a name="node-69"></a>

### LayerStyle: ColorOverlay

工作流标识 `LayerStyle: ColorOverlay`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  ColorOverlay"]
    A["background_image · IMAGE<br/>layer_image · IMAGE<br/>invert_mask · BOOLEAN<br/>blend_mode · COMBO<br/>另有 2 项"] -->|必填| N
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
| 必填 | `color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-70"></a>

### LayerStyle: ColorOverlay V2

工作流标识 `LayerStyle: ColorOverlay V2`　·　菜单 `😺dzNodes/LayerStyle`

```mermaid
flowchart LR
    N["LayerStyle  ColorOverlay V2"]
    A["background_image · IMAGE<br/>layer_image · IMAGE<br/>invert_mask · BOOLEAN<br/>blend_mode · COMBO<br/>另有 2 项"] -->|必填| N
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
| 必填 | `color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
