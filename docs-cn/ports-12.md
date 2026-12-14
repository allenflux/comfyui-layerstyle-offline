# LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerUtility: ImageBlend V2](#node-111) | `LayerUtility: ImageBlend V2` | 5 / 1 | `IMAGE` |
| [LayerUtility: ImageBlendAdvance](#node-112) | `LayerUtility: ImageBlendAdvance` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageBlendAdvance V2](#node-113) | `LayerUtility: ImageBlendAdvance V2` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageBlendAdvance V3](#node-114) | `LayerUtility: ImageBlendAdvance V3` | 12 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: ImageChannelMerge](#node-115) | `LayerUtility: ImageChannelMerge` | 4 / 1 | `IMAGE` |
| [LayerUtility: ImageChannelSplit](#node-116) | `LayerUtility: ImageChannelSplit` | 2 / 0 | `IMAGE` |
| [LayerUtility: ImageCombineAlpha](#node-117) | `LayerUtility: ImageCombineAlpha` | 2 / 0 | `IMAGE` |
| [LayerUtility: ImageHub](#node-118) | `LayerUtility: ImageHub` | 2 / 18 | `IMAGE` · `MASK` |
| [LayerUtility: ImageOpacity](#node-119) | `LayerUtility: ImageOpacity` | 3 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageRemoveAlpha](#node-120) | `LayerUtility: ImageRemoveAlpha` | 3 / 1 | `IMAGE` |

<a name="node-111"></a>

### LayerUtility: ImageBlend V2

工作流标识 `LayerUtility: ImageBlend V2`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageBlend V2 · 接线图](art/node-111.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-112"></a>

### LayerUtility: ImageBlendAdvance

工作流标识 `LayerUtility: ImageBlendAdvance`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageBlendAdvance · 接线图](art/node-112.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `x_percent` | `FLOAT` | -999 ～ 999 |
| 必填 | `y_percent` | `FLOAT` | -999 ～ 999 |
| 必填 | `mirror` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `aspect_ratio` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `rotate` | `FLOAT` | -999999 ～ 999999 |
| 必填 | `transform_method` | `COMBO` | 下拉选项 |
| 必填 | `anti_aliasing` | `INT` | 0 ～ 16 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-113"></a>

### LayerUtility: ImageBlendAdvance V2

工作流标识 `LayerUtility: ImageBlendAdvance V2`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageBlendAdvance V2 · 接线图](art/node-113.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `x_percent` | `FLOAT` | -999 ～ 999 |
| 必填 | `y_percent` | `FLOAT` | -999 ～ 999 |
| 必填 | `mirror` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `aspect_ratio` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `rotate` | `FLOAT` | -999999 ～ 999999 |
| 必填 | `transform_method` | `COMBO` | 下拉选项 |
| 必填 | `anti_aliasing` | `INT` | 0 ～ 16 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-114"></a>

### LayerUtility: ImageBlendAdvance V3

工作流标识 `LayerUtility: ImageBlendAdvance V3`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageBlendAdvance V3 · 接线图](art/node-114.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `x_percent` | `FLOAT` | -999 ～ 999 |
| 必填 | `y_percent` | `FLOAT` | -999 ～ 999 |
| 必填 | `mirror` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `aspect_ratio` | `FLOAT` | 0.01 ～ 100 |
| 必填 | `rotate` | `FLOAT` | -999999 ～ 999999 |
| 必填 | `transform_method` | `COMBO` | 下拉选项 |
| 必填 | `anti_aliasing` | `INT` | 0 ～ 16 |
| 可选 | `background_image` | `IMAGE` | 图像批次 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-115"></a>

### LayerUtility: ImageChannelMerge

工作流标识 `LayerUtility: ImageChannelMerge`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageChannelMerge · 接线图](art/node-115.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `channel_1` | `IMAGE` | 图像批次 |
| 必填 | `channel_2` | `IMAGE` | 图像批次 |
| 必填 | `channel_3` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `RGBA` / `YCbCr` / `LAB` / `HSV` |
| 可选 | `channel_4` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-116"></a>

### LayerUtility: ImageChannelSplit

工作流标识 `LayerUtility: ImageChannelSplit`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageChannelSplit · 接线图](art/node-116.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `RGBA` / `YCbCr` / `LAB` / `HSV` |
| 输出 1 | `channel_1` | `IMAGE` | 图像批次 |
| 输出 2 | `channel_2` | `IMAGE` | 图像批次 |
| 输出 3 | `channel_3` | `IMAGE` | 图像批次 |
| 输出 4 | `channel_4` | `IMAGE` | 图像批次 |

<a name="node-117"></a>

### LayerUtility: ImageCombineAlpha

工作流标识 `LayerUtility: ImageCombineAlpha`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageCombineAlpha · 接线图](art/node-117.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `RGB_image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `RGBA_image` | `IMAGE` | 图像批次 |

<a name="node-118"></a>

### LayerUtility: ImageHub

工作流标识 `LayerUtility: ImageHub`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageHub · 接线图](art/node-118.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `output` | `INT` | 1 ～ 9 |
| 必填 | `random_output` | `BOOLEAN` | 布尔值 |
| 可选 | `input1_image` | `IMAGE` | 图像批次 |
| 可选 | `input1_mask` | `MASK` | 遮罩 |
| 可选 | `input2_image` | `IMAGE` | 图像批次 |
| 可选 | `input2_mask` | `MASK` | 遮罩 |
| 可选 | `input3_image` | `IMAGE` | 图像批次 |
| 可选 | `input3_mask` | `MASK` | 遮罩 |
| 可选 | `input4_image` | `IMAGE` | 图像批次 |
| 可选 | `input4_mask` | `MASK` | 遮罩 |
| 可选 | `input5_image` | `IMAGE` | 图像批次 |
| 可选 | `input5_mask` | `MASK` | 遮罩 |
| 可选 | `input6_image` | `IMAGE` | 图像批次 |
| 可选 | `input6_mask` | `MASK` | 遮罩 |
| 可选 | `input7_image` | `IMAGE` | 图像批次 |
| 可选 | `input7_mask` | `MASK` | 遮罩 |
| 可选 | `input8_image` | `IMAGE` | 图像批次 |
| 可选 | `input8_mask` | `MASK` | 遮罩 |
| 可选 | `input9_image` | `IMAGE` | 图像批次 |
| 可选 | `input9_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-119"></a>

### LayerUtility: ImageOpacity

工作流标识 `LayerUtility: ImageOpacity`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageOpacity · 接线图](art/node-119.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-120"></a>

### LayerUtility: ImageRemoveAlpha

工作流标识 `LayerUtility: ImageRemoveAlpha`　·　菜单 `😺dzNodes/LayerUtility`

![LayerUtility: ImageRemoveAlpha · 接线图](art/node-120.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `RGBA_image` | `IMAGE` | 图像批次 |
| 必填 | `fill_background` | `BOOLEAN` | 布尔值 |
| 必填 | `background_color` | `STRING` | 文本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `RGB_image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
