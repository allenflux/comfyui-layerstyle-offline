# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `LayerMask: SegformerClothesPipelineLoader` · Menu `😺dzNodes/LayerMask`

![LayerMask: Segformer Clothes Pipeline · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `face` | `BOOLEAN` | Boolean |
| Required | `hair` | `BOOLEAN` | Boolean |
| Required | `hat` | `BOOLEAN` | Boolean |
| Required | `sunglass` | `BOOLEAN` | Boolean |
| Required | `left_arm` | `BOOLEAN` | Boolean |
| Required | `right_arm` | `BOOLEAN` | Boolean |
| Required | `left_leg` | `BOOLEAN` | Boolean |
| Required | `right_leg` | `BOOLEAN` | Boolean |
| Required | `left_shoe` | `BOOLEAN` | Boolean |
| Required | `right_shoe` | `BOOLEAN` | Boolean |
| Required | `upper_clothes` | `BOOLEAN` | Boolean |
| Required | `skirt` | `BOOLEAN` | Boolean |
| Required | `pants` | `BOOLEAN` | Boolean |
| Required | `dress` | `BOOLEAN` | Boolean |
| Required | `belt` | `BOOLEAN` | Boolean |
| Required | `bag` | `BOOLEAN` | Boolean |
| Required | `scarf` | `BOOLEAN` | Boolean |
| Output 1 | `segformer_pipeline` | `SegPipeline` | — |

<a name="node-62"></a>

### LayerMask: Segformer Clothes Setting

Workflow ID `LayerMask: SegformerClothesSetting` · Menu `😺dzNodes/LayerMask`

![LayerMask: Segformer Clothes Setting · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `face` | `BOOLEAN` | Boolean |
| Required | `hair` | `BOOLEAN` | Boolean |
| Required | `hat` | `BOOLEAN` | Boolean |
| Required | `sunglass` | `BOOLEAN` | Boolean |
| Required | `left_arm` | `BOOLEAN` | Boolean |
| Required | `right_arm` | `BOOLEAN` | Boolean |
| Required | `left_leg` | `BOOLEAN` | Boolean |
| Required | `right_leg` | `BOOLEAN` | Boolean |
| Required | `left_shoe` | `BOOLEAN` | Boolean |
| Required | `right_shoe` | `BOOLEAN` | Boolean |
| Required | `upper_clothes` | `BOOLEAN` | Boolean |
| Required | `skirt` | `BOOLEAN` | Boolean |
| Required | `pants` | `BOOLEAN` | Boolean |
| Required | `dress` | `BOOLEAN` | Boolean |
| Required | `belt` | `BOOLEAN` | Boolean |
| Required | `bag` | `BOOLEAN` | Boolean |
| Required | `scarf` | `BOOLEAN` | Boolean |
| Output 1 | `segformer_clothes_setting` | `LS_SEGFORMER_SETTING` | — |

<a name="node-63"></a>

### LayerMask: Segformer Fashion Pipeline

Workflow ID `LayerMask: SegformerFashionPipelineLoader` · Menu `😺dzNodes/LayerMask`

![LayerMask: Segformer Fashion Pipeline · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `shirt` | `BOOLEAN` | Boolean |
| Required | `top` | `BOOLEAN` | Boolean |
| Required | `sweater` | `BOOLEAN` | Boolean |
| Required | `cardigan` | `BOOLEAN` | Boolean |
| Required | `jacket` | `BOOLEAN` | Boolean |
| Required | `vest` | `BOOLEAN` | Boolean |
| Required | `pants` | `BOOLEAN` | Boolean |
| Required | `shorts` | `BOOLEAN` | Boolean |
| Required | `skirt` | `BOOLEAN` | Boolean |
| Required | `coat` | `BOOLEAN` | Boolean |
| Required | `dress` | `BOOLEAN` | Boolean |
| Required | `jumpsuit` | `BOOLEAN` | Boolean |
| Required | `cape` | `BOOLEAN` | Boolean |
| Required | `glasses` | `BOOLEAN` | Boolean |
| Required | `hat` | `BOOLEAN` | Boolean |
| Required | `hairaccessory` | `BOOLEAN` | Boolean |
| Required | `tie` | `BOOLEAN` | Boolean |
| Required | `glove` | `BOOLEAN` | Boolean |
| Required | `watch` | `BOOLEAN` | Boolean |
| Required | `belt` | `BOOLEAN` | Boolean |
| Required | `legwarmer` | `BOOLEAN` | Boolean |
| Required | `tights` | `BOOLEAN` | Boolean |
| Required | `sock` | `BOOLEAN` | Boolean |
| Required | `shoe` | `BOOLEAN` | Boolean |
| Required | `bagwallet` | `BOOLEAN` | Boolean |
| Required | `scarf` | `BOOLEAN` | Boolean |
| Required | `umbrella` | `BOOLEAN` | Boolean |
| Required | `hood` | `BOOLEAN` | Boolean |
| Required | `collar` | `BOOLEAN` | Boolean |
| Required | `lapel` | `BOOLEAN` | Boolean |
| Required | `epaulette` | `BOOLEAN` | Boolean |
| Required | `sleeve` | `BOOLEAN` | Boolean |
| Required | `pocket` | `BOOLEAN` | Boolean |
| Required | `neckline` | `BOOLEAN` | Boolean |
| Required | `buckle` | `BOOLEAN` | Boolean |
| Required | `zipper` | `BOOLEAN` | Boolean |
| Required | `applique` | `BOOLEAN` | Boolean |
| Required | `bead` | `BOOLEAN` | Boolean |
| Required | `bow` | `BOOLEAN` | Boolean |
| Required | `flower` | `BOOLEAN` | Boolean |
| Required | `fringe` | `BOOLEAN` | Boolean |
| Required | `ribbon` | `BOOLEAN` | Boolean |
| Required | `rivet` | `BOOLEAN` | Boolean |
| Required | `ruffle` | `BOOLEAN` | Boolean |
| Required | `sequin` | `BOOLEAN` | Boolean |
| Required | `tassel` | `BOOLEAN` | Boolean |
| Output 1 | `segformer_pipeline` | `SegPipeline` | — |

<a name="node-64"></a>

### LayerMask: Segformer Fashion Setting

Workflow ID `LayerMask: SegformerFashionSetting` · Menu `😺dzNodes/LayerMask`

![LayerMask: Segformer Fashion Setting · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `shirt` | `BOOLEAN` | Boolean |
| Required | `top` | `BOOLEAN` | Boolean |
| Required | `sweater` | `BOOLEAN` | Boolean |
| Required | `cardigan` | `BOOLEAN` | Boolean |
| Required | `jacket` | `BOOLEAN` | Boolean |
| Required | `vest` | `BOOLEAN` | Boolean |
| Required | `pants` | `BOOLEAN` | Boolean |
| Required | `shorts` | `BOOLEAN` | Boolean |
| Required | `skirt` | `BOOLEAN` | Boolean |
| Required | `coat` | `BOOLEAN` | Boolean |
| Required | `dress` | `BOOLEAN` | Boolean |
| Required | `jumpsuit` | `BOOLEAN` | Boolean |
| Required | `cape` | `BOOLEAN` | Boolean |
| Required | `glasses` | `BOOLEAN` | Boolean |
| Required | `hat` | `BOOLEAN` | Boolean |
| Required | `hairaccessory` | `BOOLEAN` | Boolean |
| Required | `tie` | `BOOLEAN` | Boolean |
| Required | `glove` | `BOOLEAN` | Boolean |
| Required | `watch` | `BOOLEAN` | Boolean |
| Required | `belt` | `BOOLEAN` | Boolean |
| Required | `legwarmer` | `BOOLEAN` | Boolean |
| Required | `tights` | `BOOLEAN` | Boolean |
| Required | `sock` | `BOOLEAN` | Boolean |
| Required | `shoe` | `BOOLEAN` | Boolean |
| Required | `bagwallet` | `BOOLEAN` | Boolean |
| Required | `scarf` | `BOOLEAN` | Boolean |
| Required | `umbrella` | `BOOLEAN` | Boolean |
| Required | `hood` | `BOOLEAN` | Boolean |
| Required | `collar` | `BOOLEAN` | Boolean |
| Required | `lapel` | `BOOLEAN` | Boolean |
| Required | `epaulette` | `BOOLEAN` | Boolean |
| Required | `sleeve` | `BOOLEAN` | Boolean |
| Required | `pocket` | `BOOLEAN` | Boolean |
| Required | `neckline` | `BOOLEAN` | Boolean |
| Required | `buckle` | `BOOLEAN` | Boolean |
| Required | `zipper` | `BOOLEAN` | Boolean |
| Required | `applique` | `BOOLEAN` | Boolean |
| Required | `bead` | `BOOLEAN` | Boolean |
| Required | `bow` | `BOOLEAN` | Boolean |
| Required | `flower` | `BOOLEAN` | Boolean |
| Required | `fringe` | `BOOLEAN` | Boolean |
| Required | `ribbon` | `BOOLEAN` | Boolean |
| Required | `rivet` | `BOOLEAN` | Boolean |
| Required | `ruffle` | `BOOLEAN` | Boolean |
| Required | `sequin` | `BOOLEAN` | Boolean |
| Required | `tassel` | `BOOLEAN` | Boolean |
| Output 1 | `segformer_fashion_setting` | `LS_SEGFORMER_SETTING` | — |

<a name="node-65"></a>

### LayerMask: Segformer Ultra V2

Workflow ID `LayerMask: SegformerUltraV2` · Menu `😺dzNodes/LayerMask`

![LayerMask: Segformer Ultra V2 · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segformer_pipeline` | `SegPipeline` | — |
| Required | `detail_method` | `COMBO` | Dropdown |
| Required | `detail_erode` | `INT` | 1 to 255 |
| Required | `detail_dilate` | `INT` | 1 to 255 |
| Required | `black_point` | `FLOAT` | 0.01 to 0.98 |
| Required | `white_point` | `FLOAT` | 0.02 to 0.99 |
| Required | `process_detail` | `BOOLEAN` | Boolean |
| Required | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| Required | `max_megapixels` | `FLOAT` | 1 to 999 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-66"></a>

### LayerMask: Segformer Ultra V3

Workflow ID `LayerMask: SegformerUltraV3` · Menu `😺dzNodes/LayerMask`

![LayerMask: Segformer Ultra V3 · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segformer_model` | `LS_SEGFORMER_MODEL` | — |
| Required | `segformer_setting` | `LS_SEGFORMER_SETTING` | — |
| Required | `detail_method` | `COMBO` | Dropdown |
| Required | `detail_erode` | `INT` | 1 to 255 |
| Required | `detail_dilate` | `INT` | 1 to 255 |
| Required | `black_point` | `FLOAT` | 0.01 to 0.98 |
| Required | `white_point` | `FLOAT` | 0.02 to 0.99 |
| Required | `process_detail` | `BOOLEAN` | Boolean |
| Required | `max_megapixels` | `FLOAT` | 1 to 999 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-67"></a>

### LayerMask: Shadow &amp; Highlight Mask

Workflow ID `LayerMask: Shadow & Highlight Mask` · Menu `😺dzNodes/LayerMask`

![LayerMask: Shadow & Highlight Mask · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `shadow_level_offset` | `INT` | -99 to 99 |
| Required | `shadow_range` | `FLOAT` | 0.01 to 0.99 |
| Required | `highlight_level_offset` | `INT` | -99 to 99 |
| Required | `highlight_range` | `FLOAT` | 0.01 to 0.99 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `shadow_mask` | `MASK` | Mask |
| Output 2 | `highlight_mask` | `MASK` | Mask |

<a name="node-68"></a>

### LayerMask: Shadow Highlight Mask V2

Workflow ID `LayerMask: ShadowHighlightMaskV2` · Menu `😺dzNodes/LayerMask`

![LayerMask: Shadow Highlight Mask V2 · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `shadow_level_offset` | `INT` | -99 to 99 |
| Required | `shadow_range` | `FLOAT` | 0.01 to 0.99 |
| Required | `highlight_level_offset` | `INT` | -99 to 99 |
| Required | `highlight_range` | `FLOAT` | 0.01 to 0.99 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `shadow_mask` | `MASK` | Mask |
| Output 2 | `highlight_mask` | `MASK` | Mask |

<a name="node-69"></a>

### LayerStyle: ColorOverlay

Workflow ID `LayerStyle: ColorOverlay` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: ColorOverlay · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-70"></a>

### LayerStyle: ColorOverlay V2

Workflow ID `LayerStyle: ColorOverlay V2` · Menu `😺dzNodes/LayerStyle`

![LayerStyle: ColorOverlay V2 · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `layer_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `opacity` | `INT` | 0 to 100 |
| Required | `color` | `STRING` | Text |
| Optional | `layer_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
