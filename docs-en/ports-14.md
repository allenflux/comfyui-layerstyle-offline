# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: Restore Pad Image Batch](#node-131) | `LayerUtility: Restore Pad Image Batch` | 2 / 0 | `IMAGE` |
| [LayerUtility: RestoreCropBox](#node-132) | `LayerUtility: RestoreCropBox` | 4 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: RoundedRectangle](#node-133) | `LayerUtility: RoundedRectangle` | 12 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: SimpleTextImage](#node-134) | `LayerUtility: SimpleTextImage` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: TextImage](#node-135) | `LayerUtility: TextImage` | 14 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: TextImage V2](#node-136) | `LayerUtility: TextImage V2` | 14 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: VQA Prompt](#node-137) | `LayerUtility: VQAPrompt` | 3 / 0 | `STRING` |
| [LayerUtility: Any Rerouter](#node-138) | `LayerUtility: AnyRerouter` | 1 / 0 | `*` |
| [LayerUtility: Boolean](#node-139) | `LayerUtility: Boolean` | 1 / 0 | `BOOLEAN` · `STRING` |
| [LayerUtility: Boolean Operator](#node-140) | `LayerUtility: BooleanOperator` | 3 / 0 | `BOOLEAN` |

<a name="node-131"></a>

### LayerUtility: Restore Pad Image Batch

Workflow ID `LayerUtility: Restore Pad Image Batch` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: Restore Pad Image Batch · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `original_batch_length` | `INT` | Connected input |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-132"></a>

### LayerUtility: RestoreCropBox

Workflow ID `LayerUtility: RestoreCropBox` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: RestoreCropBox · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_image` | `IMAGE` | Image batch |
| Required | `croped_image` | `IMAGE` | Image batch |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `crop_box` | `BOX` | — |
| Optional | `croped_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-133"></a>

### LayerUtility: RoundedRectangle

Workflow ID `LayerUtility: RoundedRectangle` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: RoundedRectangle · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `rounded_rect_radius` | `INT` | 0 to 100 |
| Required | `anti_aliasing` | `INT` | 0 to 16 |
| Required | `top` | `FLOAT` | -100 to 100 |
| Required | `bottom` | `FLOAT` | -100 to 100 |
| Required | `left` | `FLOAT` | -100 to 100 |
| Required | `right` | `FLOAT` | -100 to 100 |
| Required | `detect` | `COMBO` | Dropdown |
| Required | `obj_ext_top` | `FLOAT` | -100 to 100 |
| Required | `obj_ext_bottom` | `FLOAT` | -100 to 100 |
| Required | `obj_ext_left` | `FLOAT` | -100 to 100 |
| Required | `obj_ext_right` | `FLOAT` | -100 to 100 |
| Optional | `object_mask` | `MASK` | Mask |
| Optional | `crop_box` | `BOX` | — |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-134"></a>

### LayerUtility: SimpleTextImage

Workflow ID `LayerUtility: SimpleTextImage` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: SimpleTextImage · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `font_file` | `COMBO` | Dropdown |
| Required | `align` | `COMBO` | Dropdown |
| Required | `char_per_line` | `INT` | 1 to 8096 |
| Required | `leading` | `INT` | 0 to 8096 |
| Required | `font_size` | `INT` | 1 to 2500 |
| Required | `text_color` | `STRING` | Text |
| Required | `stroke_width` | `INT` | 0 to 8096 |
| Required | `stroke_color` | `STRING` | Text |
| Required | `x_offset` | `INT` | 0 to 8096 |
| Required | `y_offset` | `INT` | 0 to 8096 |
| Required | `width` | `INT` | 1 to 8096 |
| Required | `height` | `INT` | 1 to 8096 |
| Optional | `size_as` | `*` | Wildcard |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-135"></a>

### LayerUtility: TextImage

Workflow ID `LayerUtility: TextImage` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: TextImage · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `font_file` | `COMBO` | Dropdown |
| Required | `spacing` | `INT` | -9999 to 9999 |
| Required | `leading` | `INT` | -9999 to 9999 |
| Required | `horizontal_border` | `FLOAT` | -100 to 100 |
| Required | `vertical_border` | `FLOAT` | -100 to 100 |
| Required | `scale` | `FLOAT` | 0.1 to 999 |
| Required | `variation_range` | `INT` | 0 to 100 |
| Required | `variation_seed` | `INT` | Integer |
| Required | `layout` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 4 to 999999 |
| Required | `height` | `INT` | 4 to 999999 |
| Required | `text_color` | `STRING` | Text |
| Required | `background_color` | `STRING` | Text |
| Optional | `size_as` | `*` | Wildcard |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-136"></a>

### LayerUtility: TextImage V2

Workflow ID `LayerUtility: TextImage V2` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: TextImage V2 · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `font_file` | `COMBO` | Dropdown |
| Required | `spacing` | `INT` | -9999 to 9999 |
| Required | `leading` | `INT` | -9999 to 9999 |
| Required | `horizontal_border` | `FLOAT` | -100 to 100 |
| Required | `vertical_border` | `FLOAT` | -100 to 100 |
| Required | `scale` | `FLOAT` | 0.1 to 999 |
| Required | `variation_range` | `INT` | 0 to 100 |
| Required | `variation_seed` | `INT` | Integer |
| Required | `layout` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 4 to 999999 |
| Required | `height` | `INT` | 4 to 999999 |
| Required | `text_color` | `STRING` | Text |
| Required | `background_color` | `STRING` | Text |
| Optional | `size_as` | `*` | Wildcard |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-137"></a>

### LayerUtility: VQA Prompt

Workflow ID `LayerUtility: VQAPrompt` · Menu `😺dzNodes/LayerUtility`

![LayerUtility: VQA Prompt · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `vqa_model` | `VQA_MODEL` | — |
| Required | `question` | `STRING` | Text |
| Output 1 | `text` | `STRING` | List |

<a name="node-138"></a>

### LayerUtility: Any Rerouter

Workflow ID `LayerUtility: AnyRerouter` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Any Rerouter · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any` | `*` | Wildcard |
| Output 1 | `any` | `*` | Wildcard |

<a name="node-139"></a>

### LayerUtility: Boolean

Workflow ID `LayerUtility: Boolean` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Boolean · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bool_value` | `BOOLEAN` | Boolean |
| Output 1 | `boolean` | `BOOLEAN` | Boolean |
| Output 2 | `string` | `STRING` | Text |

<a name="node-140"></a>

### LayerUtility: Boolean Operator

Workflow ID `LayerUtility: BooleanOperator` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Boolean Operator · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `a` | `*` | Wildcard |
| Required | `b` | `*` | Wildcard |
| Required | `operator` | `COMBO` | Dropdown |
| Output 1 | `output` | `BOOLEAN` | Boolean |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
