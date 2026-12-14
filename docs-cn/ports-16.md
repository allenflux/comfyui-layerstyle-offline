# LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerUtility: Number Calculator V2](#node-151) | `LayerUtility: NumberCalculatorV2` | 3 / 2 | `INT` · `FLOAT` · `STRING` |
| [LayerUtility: PrintInfo](#node-152) | `LayerUtility: PrintInfo` | 1 / 0 | `STRING` |
| [LayerUtility: Random Generator](#node-153) | `LayerUtility: RandomGenerator` | 4 / 1 | `INT` · `FLOAT` · `BOOLEAN` |
| [LayerUtility: Random Generator V2](#node-154) | `LayerUtility: RandomGeneratorV2` | 5 / 1 | `INT` · `FLOAT` · `BOOLEAN` |
| [LayerUtility: RGB Value](#node-155) | `LayerUtility: RGB Value` | 1 / 0 | `INT` |
| [LayerUtility: Seed](#node-156) | `LayerUtility: Seed` | 1 / 0 | `INT` |
| [LayerUtility: String](#node-157) | `LayerUtility: String` | 1 / 0 | `STRING` |
| [LayerUtility: String Condition](#node-158) | `LayerUtility: StringCondition` | 3 / 0 | `BOOLEAN` · `STRING` |
| [LayerUtility: Switch Case](#node-159) | `LayerUtility: SwitchCase` | 5 / 3 | `*` |
| [LayerUtility: Text Preseter](#node-160) | `LayerUtility: TextPreseter` | 2 / 1 | `LS_TEXT_PRESET` |

<a name="node-151"></a>

### LayerUtility: Number Calculator V2

工作流标识 `LayerUtility: NumberCalculatorV2`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Number Calculator V2 · 接线图](art/node-151.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a_value` | `STRING` | 文本 |
| 必填 | `b_value` | `STRING` | 文本 |
| 必填 | `operator` | `COMBO` | 下拉选项 |
| 可选 | `a` | `*` | 通配类型 |
| 可选 | `b` | `*` | 通配类型 |
| 输出 1 | `int` | `INT` | 整数 |
| 输出 2 | `float` | `FLOAT` | 浮点数 |
| 输出 3 | `string` | `STRING` | 文本 |

<a name="node-152"></a>

### LayerUtility: PrintInfo

工作流标识 `LayerUtility: PrintInfo`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: PrintInfo · 接线图](art/node-152.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 通配类型 |
| 输出 1 | `text` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-153"></a>

### LayerUtility: Random Generator

工作流标识 `LayerUtility: RandomGenerator`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Random Generator · 接线图](art/node-153.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `min_value` | `FLOAT` | 浮点数 |
| 必填 | `max_value` | `FLOAT` | 浮点数 |
| 必填 | `float_decimal_places` | `INT` | 1 ～ 14 |
| 必填 | `fix_seed` | `BOOLEAN` | 布尔值 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `int` | `INT` | 整数 |
| 输出 2 | `float` | `FLOAT` | 浮点数 |
| 输出 3 | `bool` | `BOOLEAN` | 布尔值 |

<a name="node-154"></a>

### LayerUtility: Random Generator V2

工作流标识 `LayerUtility: RandomGeneratorV2`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Random Generator V2 · 接线图](art/node-154.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `min_value` | `FLOAT` | 浮点数 |
| 必填 | `max_value` | `FLOAT` | 浮点数 |
| 必填 | `least` | `FLOAT` | 浮点数 |
| 必填 | `float_decimal_places` | `INT` | 1 ～ 14 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `int` | `INT` | 整数 |
| 输出 2 | `float` | `FLOAT` | 浮点数 |
| 输出 3 | `bool` | `BOOLEAN` | 布尔值 |

<a name="node-155"></a>

### LayerUtility: RGB Value

工作流标识 `LayerUtility: RGB Value`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: RGB Value · 接线图](art/node-155.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color_value` | `*` | 通配类型 |
| 输出 1 | `R` | `INT` | 整数 |
| 输出 2 | `G` | `INT` | 整数 |
| 输出 3 | `B` | `INT` | 整数 |

<a name="node-156"></a>

### LayerUtility: Seed

工作流标识 `LayerUtility: Seed`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Seed · 接线图](art/node-156.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `seed` | `INT` | 整数 |

<a name="node-157"></a>

### LayerUtility: String

工作流标识 `LayerUtility: String`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: String · 接线图](art/node-157.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 输出 1 | `string` | `STRING` | 文本 |

<a name="node-158"></a>

### LayerUtility: String Condition

工作流标识 `LayerUtility: StringCondition`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: String Condition · 接线图](art/node-158.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `condition` | `COMBO` | 下拉选项 |
| 必填 | `sub_string` | `STRING` | 文本 |
| 输出 1 | `output` | `BOOLEAN` | 布尔值 |
| 输出 2 | `string` | `STRING` | 文本 |

<a name="node-159"></a>

### LayerUtility: Switch Case

工作流标识 `LayerUtility: SwitchCase`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Switch Case · 接线图](art/node-159.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `switch_condition` | `STRING` | 文本 |
| 必填 | `case_1` | `STRING` | 文本 |
| 必填 | `case_2` | `STRING` | 文本 |
| 必填 | `case_3` | `STRING` | 文本 |
| 必填 | `input_default` | `*` | 通配类型 |
| 可选 | `input_1` | `*` | 通配类型 |
| 可选 | `input_2` | `*` | 通配类型 |
| 可选 | `input_3` | `*` | 通配类型 |
| 输出 1 | `?` | `*` | 通配类型 |

<a name="node-160"></a>

### LayerUtility: Text Preseter

工作流标识 `LayerUtility: TextPreseter`　·　菜单 `😺dzNodes/LayerUtility/Data`

![LayerUtility: Text Preseter · 接线图](art/node-160.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `title` | `STRING` | 文本 |
| 必填 | `content` | `STRING` | 文本 |
| 可选 | `text_preset` | `LS_TEXT_PRESET` | — |
| 输出 1 | `text_preset` | `LS_TEXT_PRESET` | — |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
