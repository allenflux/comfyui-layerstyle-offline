# LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerUtility: Boolean Operator V2](#node-141) | `LayerUtility: BooleanOperatorV2` | 3 / 2 | `BOOLEAN` · `STRING` |
| [LayerUtility: Choice Text Preset](#node-142) | `LayerUtility: ChoiceTextPreset` | 5 / 0 | `STRING` |
| [LayerUtility: Float](#node-143) | `LayerUtility: Float` | 1 / 0 | `FLOAT` · `STRING` |
| [LayerUtility: Gray Value](#node-144) | `LayerUtility: GrayValue` | 1 / 0 | `INT` |
| [LayerUtility: HSV Value](#node-145) | `LayerUtility: HSV Value` | 1 / 0 | `INT` |
| [LayerUtility: If](#node-146) | `LayerUtility: If `（末尾含一个空格） | 3 / 0 | `*` |
| [LayerUtility: Image Batch To List(Multi)](#node-147) | `LayerUtility: ImageBatchToList` | 2 / 0 | `IMAGE` |
| [LayerUtility: Image List To Batch(Multi)](#node-148) | `LayerUtility: ImageListToBatch` | 1 / 0 | `IMAGE` |
| [LayerUtility: Integer](#node-149) | `LayerUtility: Integer` | 1 / 0 | `INT` · `STRING` |
| [LayerUtility: Number Calculator](#node-150) | `LayerUtility: NumberCalculator` | 3 / 0 | `INT` · `FLOAT` |

<a name="node-141"></a>

### LayerUtility: Boolean Operator V2

工作流标识 `LayerUtility: BooleanOperatorV2`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Boolean Operator V2 · 接线图](art/node-141.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a_value` | `STRING` | 文本 |
| 必填 | `b_value` | `STRING` | 文本 |
| 必填 | `operator` | `COMBO` | 下拉选项 |
| 可选 | `a` | `*` | 通配类型 |
| 可选 | `b` | `*` | 通配类型 |
| 输出 1 | `output` | `BOOLEAN` | 布尔值 |
| 输出 2 | `string` | `STRING` | 文本 |

<a name="node-142"></a>

### LayerUtility: Choice Text Preset

工作流标识 `LayerUtility: ChoiceTextPreset`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Choice Text Preset · 接线图](art/node-142.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_preset` | `LS_TEXT_PRESET` | — |
| 必填 | `choice_title` | `STRING` | 文本 |
| 必填 | `random_choice` | `BOOLEAN` | 布尔值 |
| 必填 | `default` | `INT` | 0 ～ 10000.0 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `title` | `STRING` | 文本 |
| 输出 2 | `content` | `STRING` | 文本 |

<a name="node-143"></a>

### LayerUtility: Float

工作流标识 `LayerUtility: Float`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Float · 接线图](art/node-143.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `float_value` | `FLOAT` | 浮点数 |
| 输出 1 | `float` | `FLOAT` | 浮点数 |
| 输出 2 | `string` | `STRING` | 文本 |

<a name="node-144"></a>

### LayerUtility: Gray Value

工作流标识 `LayerUtility: GrayValue`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Gray Value · 接线图](art/node-144.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color_value` | `*` | 通配类型 |
| 输出 1 | `gray(256_level)` | `INT` | 整数 |
| 输出 2 | `gray(100_level)` | `INT` | 整数 |

<a name="node-145"></a>

### LayerUtility: HSV Value

工作流标识 `LayerUtility: HSV Value`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: HSV Value · 接线图](art/node-145.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color_value` | `*` | 通配类型 |
| 输出 1 | `H` | `INT` | 整数 |
| 输出 2 | `S` | `INT` | 整数 |
| 输出 3 | `V` | `INT` | 整数 |

<a name="node-146"></a>

### LayerUtility: If

工作流标识 `LayerUtility: If `（末尾含一个空格）　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: If · 接线图](art/node-146.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `if_condition` | `*` | 通配类型 |
| 必填 | `when_TRUE` | `*` | 通配类型 |
| 必填 | `when_FALSE` | `*` | 通配类型 |
| 输出 1 | `?` | `*` | 通配类型 |

<a name="node-147"></a>

### LayerUtility: Image Batch To List(Multi)

工作流标识 `LayerUtility: ImageBatchToList`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Image Batch To List(Multi) · 接线图](art/node-147.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 输出 1 | `image` | `IMAGE` | 列表 |

<a name="node-148"></a>

### LayerUtility: Image List To Batch(Multi)

工作流标识 `LayerUtility: ImageListToBatch`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Image List To Batch(Multi) · 接线图](art/node-148.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-149"></a>

### LayerUtility: Integer

工作流标识 `LayerUtility: Integer`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Integer · 接线图](art/node-149.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `int_value` | `INT` | 整数 |
| 输出 1 | `int` | `INT` | 整数 |
| 输出 2 | `string` | `STRING` | 文本 |

<a name="node-150"></a>

### LayerUtility: Number Calculator

工作流标识 `LayerUtility: NumberCalculator`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Number Calculator · 接线图](art/node-150.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a` | `*` | 通配类型 |
| 必填 | `b` | `*` | 通配类型 |
| 必填 | `operator` | `COMBO` | 下拉选项 |
| 输出 1 | `int` | `INT` | 整数 |
| 输出 2 | `float` | `FLOAT` | 浮点数 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
