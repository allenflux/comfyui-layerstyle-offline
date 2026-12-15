# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: TextBox](#node-161) | `LayerUtility: TextBox` | 1 / 0 | `STRING` |
| [LayerUtility: TextJoin](#node-162) | `LayerUtility: TextJoin` | 1 / 3 | `STRING` |
| [LayerUtility: TextJoinV2](#node-163) | `LayerUtility: TextJoinV2` | 2 / 3 | `STRING` |
| [LayerUtility: XY to Percent](#node-164) | `LayerUtility: XY to Percent` | 4 / 0 | `FLOAT` |
| [LayerUtility: Batch Selector](#node-165) | `LayerUtility: BatchSelector` | 1 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: Image Tagger Save](#node-166) | `LayerUtility: ImageTaggerSave` | 8 / 0 | Output node |
| [LayerUtility: Image Tagger Save V2](#node-167) | `LayerUtility: ImageTaggerSaveV2` | 10 / 0 | Output node |
| [LayerUtility: Load Images From Path](#node-168) | `LayerUtility: LoadImagesFromPath` | 1 / 2 | `IMAGE` · `MASK` · `STRING` … |
| [LayerUtility: Purge VRAM](#node-169) | `LayerUtility: PurgeVRAM` | 3 / 0 | Output node |
| [LayerUtility: Purge VRAM V2](#node-170) | `LayerUtility: PurgeVRAM V2` | 3 / 0 | `*` |

<a name="node-161"></a>

### LayerUtility: TextBox

Workflow ID `LayerUtility: TextBox` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: TextBox · wiring diagram](../docs-cn/art/node-161.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Output 1 | `text` | `STRING` | Text |

<a name="node-162"></a>

### LayerUtility: TextJoin

Workflow ID `LayerUtility: TextJoin` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: TextJoin · wiring diagram](../docs-cn/art/node-162.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text_1` | `STRING` | Text |
| Optional | `text_2` | `STRING` | Text |
| Optional | `text_3` | `STRING` | Text |
| Optional | `text_4` | `STRING` | Text |
| Output 1 | `text` | `STRING` | Text |

<a name="node-163"></a>

### LayerUtility: TextJoinV2

Workflow ID `LayerUtility: TextJoinV2` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: TextJoinV2 · wiring diagram](../docs-cn/art/node-163.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text_1` | `STRING` | Connected input |
| Required | `delimiter` | `STRING` | Text |
| Optional | `text_2` | `STRING` | Connected input |
| Optional | `text_3` | `STRING` | Connected input |
| Optional | `text_4` | `STRING` | Connected input |
| Output 1 | `text` | `STRING` | Text |

<a name="node-164"></a>

### LayerUtility: XY to Percent

Workflow ID `LayerUtility: XY to Percent` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: XY to Percent · wiring diagram](../docs-cn/art/node-164.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `x` | `INT` | -99999 to 99999 |
| Required | `y` | `INT` | -99999 to 99999 |
| Output 1 | `x_percent` | `FLOAT` | Float |
| Output 2 | `y_percent` | `FLOAT` | Float |

<a name="node-165"></a>

### LayerUtility: Batch Selector

Workflow ID `LayerUtility: BatchSelector` · Menu `😺dzNodes/LayerUtility/SystemIO`

![LayerUtility: Batch Selector · wiring diagram](../docs-cn/art/node-165.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `select` | `STRING` | Text |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `masks` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-166"></a>

### LayerUtility: Image Tagger Save

Workflow ID `LayerUtility: ImageTaggerSave` · Menu `😺dzNodes/LayerUtility/SystemIO`

![LayerUtility: Image Tagger Save · wiring diagram](../docs-cn/art/node-166.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `tag_text` | `STRING` | Connected input |
| Required | `custom_path` | `STRING` | Text |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `timestamp` | `COMBO` | Dropdown |
| Required | `format` | `COMBO` | `png` / `jpg` |
| Required | `quality` | `INT` | 10 to 100 |
| Required | `preview` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-167"></a>

### LayerUtility: Image Tagger Save V2

Workflow ID `LayerUtility: ImageTaggerSaveV2` · Menu `😺dzNodes/LayerUtility/SystemIO`

![LayerUtility: Image Tagger Save V2 · wiring diagram](../docs-cn/art/node-167.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `tag_text` | `STRING` | Connected input |
| Required | `custom_path` | `STRING` | Text |
| Required | `custom_filename` | `STRING` | Text |
| Required | `remove_custom_filename_ext` | `BOOLEAN` | Boolean |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `timestamp` | `COMBO` | Dropdown |
| Required | `format` | `COMBO` | `png` / `jpg` |
| Required | `quality` | `INT` | 10 to 100 |
| Required | `preview` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-168"></a>

### LayerUtility: Load Images From Path

Workflow ID `LayerUtility: LoadImagesFromPath` · Menu `😺dzNodes/LayerUtility/SystemIO`

![LayerUtility: Load Images From Path · wiring diagram](../docs-cn/art/node-168.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `path` | `STRING` | Text |
| Optional | `image_load_cap` | `INT` | 0 to 999999 |
| Optional | `select_every_nth` | `INT` | 1 to 999999 |
| Output 1 | `images` | `IMAGE` | List |
| Output 2 | `masks` | `MASK` | List |
| Output 3 | `file_name` | `STRING` | List |
| Output 4 | `frame_count` | `INT` | Integer |

<a name="node-169"></a>

### LayerUtility: Purge VRAM

Workflow ID `LayerUtility: PurgeVRAM` · Menu `😺dzNodes/LayerUtility/SystemIO`

![LayerUtility: Purge VRAM · wiring diagram](../docs-cn/art/node-169.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Wildcard |
| Required | `purge_cache` | `BOOLEAN` | Boolean |
| Required | `purge_models` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-170"></a>

### LayerUtility: Purge VRAM V2

Workflow ID `LayerUtility: PurgeVRAM V2` · Menu `😺dzNodes/LayerUtility/SystemIO`

![LayerUtility: Purge VRAM V2 · wiring diagram](../docs-cn/art/node-170.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Wildcard |
| Required | `purge_cache` | `BOOLEAN` | Boolean |
| Required | `purge_models` | `BOOLEAN` | Boolean |
| Output 1 | `any` | `*` | Wildcard |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)
