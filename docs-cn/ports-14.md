# LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `LayerUtility: Restore Pad Image Batch`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: Restore Pad Image Batch · 接线图](art/node-131.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `original_batch_length` | `INT` | 接线输入 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-132"></a>

### LayerUtility: RestoreCropBox

工作流标识 `LayerUtility: RestoreCropBox`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: RestoreCropBox · 接线图](art/node-132.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `croped_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `crop_box` | `BOX` | — |
| 可选 | `croped_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-133"></a>

### LayerUtility: RoundedRectangle

工作流标识 `LayerUtility: RoundedRectangle`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: RoundedRectangle · 接线图](art/node-133.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `rounded_rect_radius` | `INT` | 0 ～ 100 |
| 必填 | `anti_aliasing` | `INT` | 0 ～ 16 |
| 必填 | `top` | `FLOAT` | -100 ～ 100 |
| 必填 | `bottom` | `FLOAT` | -100 ～ 100 |
| 必填 | `left` | `FLOAT` | -100 ～ 100 |
| 必填 | `right` | `FLOAT` | -100 ～ 100 |
| 必填 | `detect` | `COMBO` | 下拉选项 |
| 必填 | `obj_ext_top` | `FLOAT` | -100 ～ 100 |
| 必填 | `obj_ext_bottom` | `FLOAT` | -100 ～ 100 |
| 必填 | `obj_ext_left` | `FLOAT` | -100 ～ 100 |
| 必填 | `obj_ext_right` | `FLOAT` | -100 ～ 100 |
| 可选 | `object_mask` | `MASK` | 遮罩 |
| 可选 | `crop_box` | `BOX` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-134"></a>

### LayerUtility: SimpleTextImage

工作流标识 `LayerUtility: SimpleTextImage`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: SimpleTextImage · 接线图](art/node-134.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `font_file` | `COMBO` | 下拉选项 |
| 必填 | `align` | `COMBO` | 下拉选项 |
| 必填 | `char_per_line` | `INT` | 1 ～ 8096 |
| 必填 | `leading` | `INT` | 0 ～ 8096 |
| 必填 | `font_size` | `INT` | 1 ～ 2500 |
| 必填 | `text_color` | `STRING` | 文本 |
| 必填 | `stroke_width` | `INT` | 0 ～ 8096 |
| 必填 | `stroke_color` | `STRING` | 文本 |
| 必填 | `x_offset` | `INT` | 0 ～ 8096 |
| 必填 | `y_offset` | `INT` | 0 ～ 8096 |
| 必填 | `width` | `INT` | 1 ～ 8096 |
| 必填 | `height` | `INT` | 1 ～ 8096 |
| 可选 | `size_as` | `*` | 通配类型 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-135"></a>

### LayerUtility: TextImage

工作流标识 `LayerUtility: TextImage`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: TextImage · 接线图](art/node-135.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `font_file` | `COMBO` | 下拉选项 |
| 必填 | `spacing` | `INT` | -9999 ～ 9999 |
| 必填 | `leading` | `INT` | -9999 ～ 9999 |
| 必填 | `horizontal_border` | `FLOAT` | -100 ～ 100 |
| 必填 | `vertical_border` | `FLOAT` | -100 ～ 100 |
| 必填 | `scale` | `FLOAT` | 0.1 ～ 999 |
| 必填 | `variation_range` | `INT` | 0 ～ 100 |
| 必填 | `variation_seed` | `INT` | 整数 |
| 必填 | `layout` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 4 ～ 999999 |
| 必填 | `height` | `INT` | 4 ～ 999999 |
| 必填 | `text_color` | `STRING` | 文本 |
| 必填 | `background_color` | `STRING` | 文本 |
| 可选 | `size_as` | `*` | 通配类型 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-136"></a>

### LayerUtility: TextImage V2

工作流标识 `LayerUtility: TextImage V2`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: TextImage V2 · 接线图](art/node-136.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `font_file` | `COMBO` | 下拉选项 |
| 必填 | `spacing` | `INT` | -9999 ～ 9999 |
| 必填 | `leading` | `INT` | -9999 ～ 9999 |
| 必填 | `horizontal_border` | `FLOAT` | -100 ～ 100 |
| 必填 | `vertical_border` | `FLOAT` | -100 ～ 100 |
| 必填 | `scale` | `FLOAT` | 0.1 ～ 999 |
| 必填 | `variation_range` | `INT` | 0 ～ 100 |
| 必填 | `variation_seed` | `INT` | 整数 |
| 必填 | `layout` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 4 ～ 999999 |
| 必填 | `height` | `INT` | 4 ～ 999999 |
| 必填 | `text_color` | `STRING` | 文本 |
| 必填 | `background_color` | `STRING` | 文本 |
| 可选 | `size_as` | `*` | 通配类型 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-137"></a>

### LayerUtility: VQA Prompt

工作流标识 `LayerUtility: VQAPrompt`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: VQA Prompt · 接线图](art/node-137.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `vqa_model` | `VQA_MODEL` | — |
| 必填 | `question` | `STRING` | 文本 |
| 输出 1 | `text` | `STRING` | 列表 |

<a name="node-138"></a>

### LayerUtility: Any Rerouter

工作流标识 `LayerUtility: AnyRerouter`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Any Rerouter · 接线图](art/node-138.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 输出 1 | `any` | `*` | 通配类型 |

<a name="node-139"></a>

### LayerUtility: Boolean

工作流标识 `LayerUtility: Boolean`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Boolean · 接线图](art/node-139.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bool_value` | `BOOLEAN` | 布尔值 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |
| 输出 2 | `string` | `STRING` | 文本 |

<a name="node-140"></a>

### LayerUtility: Boolean Operator

工作流标识 `LayerUtility: BooleanOperator`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Boolean Operator · 接线图](art/node-140.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a` | `*` | 通配类型 |
| 必填 | `b` | `*` | 通配类型 |
| 必填 | `operator` | `COMBO` | 下拉选项 |
| 输出 1 | `output` | `BOOLEAN` | 布尔值 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
