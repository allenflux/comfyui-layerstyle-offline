# LayerStyle · 接线图册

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

![LayerStyle: OuterGlow · 接线图](art/node-081.svg)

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

![LayerStyle: OuterGlow V2 · 接线图](art/node-082.svg)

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

![LayerStyle: Stroke · 接线图](art/node-083.svg)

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

![LayerStyle: Stroke V2 · 接线图](art/node-084.svg)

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

![LayerUtility: Check Mask · 接线图](art/node-085.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `white_point` | `INT` | 1 ～ 254 |
| 必填 | `area_percent` | `INT` | 1 ～ 99 |
| 输出 1 | `bool` | `BOOLEAN` | 布尔值 |

<a name="node-86"></a>

### LayerUtility: Check Mask V2

工作流标识 `LayerUtility: CheckMaskV2`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: Check Mask V2 · 接线图](art/node-086.svg)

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

![LayerUtility: ColorImage · 接线图](art/node-087.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 4 ～ 99999 |
| 必填 | `height` | `INT` | 4 ～ 99999 |
| 必填 | `color` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-88"></a>

### LayerUtility: ColorImage V2

工作流标识 `LayerUtility: ColorImage V2`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ColorImage V2 · 接线图](art/node-088.svg)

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

![LayerUtility: ColorPicker · 接线图](art/node-089.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color` | `COLOR` | — |
| 必填 | `mode` | `COMBO` | `HEX` / `DEC` |
| 输出 1 | `value` | `STRING` | 文本 |

<a name="node-90"></a>

### LayerUtility: CropBoxResolve

工作流标识 `LayerUtility: CropBoxResolve`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: CropBoxResolve · 接线图](art/node-090.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `crop_box` | `BOX` | — |
| 输出 1 | `x` | `INT` | 整数 |
| 输出 2 | `y` | `INT` | 整数 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
