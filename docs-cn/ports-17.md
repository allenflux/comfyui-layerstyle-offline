# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerUtility: TextBox](#node-161) | `LayerUtility: TextBox` | 1 / 0 | `STRING` |
| [LayerUtility: TextJoin](#node-162) | `LayerUtility: TextJoin` | 1 / 3 | `STRING` |
| [LayerUtility: TextJoinV2](#node-163) | `LayerUtility: TextJoinV2` | 2 / 3 | `STRING` |
| [LayerUtility: XY to Percent](#node-164) | `LayerUtility: XY to Percent` | 4 / 0 | `FLOAT` |
| [LayerUtility: Batch Selector](#node-165) | `LayerUtility: BatchSelector` | 1 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: Image Tagger Save](#node-166) | `LayerUtility: ImageTaggerSave` | 8 / 0 | 执行终点 |
| [LayerUtility: Image Tagger Save V2](#node-167) | `LayerUtility: ImageTaggerSaveV2` | 10 / 0 | 执行终点 |
| [LayerUtility: Load Images From Path](#node-168) | `LayerUtility: LoadImagesFromPath` | 1 / 2 | `IMAGE` · `MASK` · `STRING` … |
| [LayerUtility: Purge VRAM](#node-169) | `LayerUtility: PurgeVRAM` | 3 / 0 | 执行终点 |
| [LayerUtility: Purge VRAM V2](#node-170) | `LayerUtility: PurgeVRAM V2` | 3 / 0 | `*` |

<a name="node-161"></a>

### LayerUtility: TextBox

工作流标识 `LayerUtility: TextBox`　·　菜单 `😺dzNodes/LayerUtility/Data`

```mermaid
flowchart LR
    N["LayerUtility  TextBox"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `text` | `STRING` | 文本 |

<a name="node-162"></a>

### LayerUtility: TextJoin

工作流标识 `LayerUtility: TextJoin`　·　菜单 `😺dzNodes/LayerUtility/Data`

```mermaid
flowchart LR
    N["LayerUtility  TextJoin"]
    A["text_1 · STRING"] -->|必填| N
    B["text_2 · STRING<br/>text_3 · STRING<br/>text_4 · STRING"] -->|可选| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_1` | `STRING` | 文本 |
| 可选 | `text_2` | `STRING` | 文本 |
| 可选 | `text_3` | `STRING` | 文本 |
| 可选 | `text_4` | `STRING` | 文本 |
| 输出 1 | `text` | `STRING` | 文本 |

<a name="node-163"></a>

### LayerUtility: TextJoinV2

工作流标识 `LayerUtility: TextJoinV2`　·　菜单 `😺dzNodes/LayerUtility/Data`

```mermaid
flowchart LR
    N["LayerUtility  TextJoinV2"]
    A["text_1 · STRING<br/>delimiter · STRING"] -->|必填| N
    B["text_2 · STRING<br/>text_3 · STRING<br/>text_4 · STRING"] -->|可选| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_1` | `STRING` | 接线输入 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 可选 | `text_2` | `STRING` | 接线输入 |
| 可选 | `text_3` | `STRING` | 接线输入 |
| 可选 | `text_4` | `STRING` | 接线输入 |
| 输出 1 | `text` | `STRING` | 文本 |

<a name="node-164"></a>

### LayerUtility: XY to Percent

工作流标识 `LayerUtility: XY to Percent`　·　菜单 `😺dzNodes/LayerUtility/Data`

```mermaid
flowchart LR
    N["LayerUtility  XY to Percent"]
    A["background_image · IMAGE<br/>layer_image · IMAGE<br/>x · INT<br/>y · INT"] -->|必填| N
    N -->|输出| Z["x_percent · FLOAT<br/>y_percent · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `x` | `INT` | -99999 ～ 99999 |
| 必填 | `y` | `INT` | -99999 ～ 99999 |
| 输出 1 | `x_percent` | `FLOAT` | 浮点数 |
| 输出 2 | `y_percent` | `FLOAT` | 浮点数 |

<a name="node-165"></a>

### LayerUtility: Batch Selector

工作流标识 `LayerUtility: BatchSelector`　·　菜单 `😺dzNodes/LayerUtility/SystemIO`

```mermaid
flowchart LR
    N["LayerUtility  Batch Selector"]
    A["select · STRING"] -->|必填| N
    B["images · IMAGE<br/>masks · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `select` | `STRING` | 文本 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-166"></a>

### LayerUtility: Image Tagger Save

工作流标识 `LayerUtility: ImageTaggerSave`　·　菜单 `😺dzNodes/LayerUtility/SystemIO`

```mermaid
flowchart LR
    N["LayerUtility  Image Tagger Save"]
    A["image · IMAGE<br/>tag_text · STRING<br/>custom_path · STRING<br/>filename_prefix · STRING<br/>另有 4 项"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `tag_text` | `STRING` | 接线输入 |
| 必填 | `custom_path` | `STRING` | 文本 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `timestamp` | `COMBO` | 下拉选项 |
| 必填 | `format` | `COMBO` | `png` / `jpg` |
| 必填 | `quality` | `INT` | 10 ～ 100 |
| 必填 | `preview` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-167"></a>

### LayerUtility: Image Tagger Save V2

工作流标识 `LayerUtility: ImageTaggerSaveV2`　·　菜单 `😺dzNodes/LayerUtility/SystemIO`

```mermaid
flowchart LR
    N["LayerUtility  Image Tagger Save V2"]
    A["image · IMAGE<br/>tag_text · STRING<br/>custom_path · STRING<br/>custom_filename · STRING<br/>另有 6 项"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `tag_text` | `STRING` | 接线输入 |
| 必填 | `custom_path` | `STRING` | 文本 |
| 必填 | `custom_filename` | `STRING` | 文本 |
| 必填 | `remove_custom_filename_ext` | `BOOLEAN` | 布尔值 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `timestamp` | `COMBO` | 下拉选项 |
| 必填 | `format` | `COMBO` | `png` / `jpg` |
| 必填 | `quality` | `INT` | 10 ～ 100 |
| 必填 | `preview` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-168"></a>

### LayerUtility: Load Images From Path

工作流标识 `LayerUtility: LoadImagesFromPath`　·　菜单 `😺dzNodes/LayerUtility/SystemIO`

```mermaid
flowchart LR
    N["LayerUtility  Load Images From Path"]
    A["path · STRING"] -->|必填| N
    B["image_load_cap · INT<br/>select_every_nth · INT"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>masks · MASK<br/>file_name · STRING<br/>frame_count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `path` | `STRING` | 文本 |
| 可选 | `image_load_cap` | `INT` | 0 ～ 999999 |
| 可选 | `select_every_nth` | `INT` | 1 ～ 999999 |
| 输出 1 | `images` | `IMAGE` | 列表 |
| 输出 2 | `masks` | `MASK` | 列表 |
| 输出 3 | `file_name` | `STRING` | 列表 |
| 输出 4 | `frame_count` | `INT` | 整数 |

<a name="node-169"></a>

### LayerUtility: Purge VRAM

工作流标识 `LayerUtility: PurgeVRAM`　·　菜单 `😺dzNodes/LayerUtility/SystemIO`

```mermaid
flowchart LR
    N["LayerUtility  Purge VRAM"]
    A["anything · *<br/>purge_cache · BOOLEAN<br/>purge_models · BOOLEAN"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 通配类型 |
| 必填 | `purge_cache` | `BOOLEAN` | 布尔值 |
| 必填 | `purge_models` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-170"></a>

### LayerUtility: Purge VRAM V2

工作流标识 `LayerUtility: PurgeVRAM V2`　·　菜单 `😺dzNodes/LayerUtility/SystemIO`

```mermaid
flowchart LR
    N["LayerUtility  Purge VRAM V2"]
    A["anything · *<br/>purge_cache · BOOLEAN<br/>purge_models · BOOLEAN"] -->|必填| N
    N -->|输出| Z["any · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 通配类型 |
| 必填 | `purge_cache` | `BOOLEAN` | 布尔值 |
| 必填 | `purge_models` | `BOOLEAN` | 布尔值 |
| 输出 1 | `any` | `*` | 通配类型 |

可作为工作流执行终点。

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
