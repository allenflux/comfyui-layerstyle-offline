# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `LayerUtility: NumberCalculatorV2` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Number Calculator V2 · wiring diagram](../docs-cn/art/node-151.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `a_value` | `STRING` | Text |
| Required | `b_value` | `STRING` | Text |
| Required | `operator` | `COMBO` | Dropdown |
| Optional | `a` | `*` | Wildcard |
| Optional | `b` | `*` | Wildcard |
| Output 1 | `int` | `INT` | Integer |
| Output 2 | `float` | `FLOAT` | Float |
| Output 3 | `string` | `STRING` | Text |

<a name="node-152"></a>

### LayerUtility: PrintInfo

Workflow ID `LayerUtility: PrintInfo` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: PrintInfo · wiring diagram](../docs-cn/art/node-152.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Wildcard |
| Output 1 | `text` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-153"></a>

### LayerUtility: Random Generator

Workflow ID `LayerUtility: RandomGenerator` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Random Generator · wiring diagram](../docs-cn/art/node-153.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `min_value` | `FLOAT` | Float |
| Required | `max_value` | `FLOAT` | Float |
| Required | `float_decimal_places` | `INT` | 1 to 14 |
| Required | `fix_seed` | `BOOLEAN` | Boolean |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `int` | `INT` | Integer |
| Output 2 | `float` | `FLOAT` | Float |
| Output 3 | `bool` | `BOOLEAN` | Boolean |

<a name="node-154"></a>

### LayerUtility: Random Generator V2

Workflow ID `LayerUtility: RandomGeneratorV2` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Random Generator V2 · wiring diagram](../docs-cn/art/node-154.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `min_value` | `FLOAT` | Float |
| Required | `max_value` | `FLOAT` | Float |
| Required | `least` | `FLOAT` | Float |
| Required | `float_decimal_places` | `INT` | 1 to 14 |
| Required | `seed` | `INT` | Integer |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `int` | `INT` | Integer |
| Output 2 | `float` | `FLOAT` | Float |
| Output 3 | `bool` | `BOOLEAN` | Boolean |

<a name="node-155"></a>

### LayerUtility: RGB Value

Workflow ID `LayerUtility: RGB Value` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: RGB Value · wiring diagram](../docs-cn/art/node-155.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color_value` | `*` | Wildcard |
| Output 1 | `R` | `INT` | Integer |
| Output 2 | `G` | `INT` | Integer |
| Output 3 | `B` | `INT` | Integer |

<a name="node-156"></a>

### LayerUtility: Seed

Workflow ID `LayerUtility: Seed` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Seed · wiring diagram](../docs-cn/art/node-156.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Output 1 | `seed` | `INT` | Integer |

<a name="node-157"></a>

### LayerUtility: String

Workflow ID `LayerUtility: String` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: String · wiring diagram](../docs-cn/art/node-157.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Output 1 | `string` | `STRING` | Text |

<a name="node-158"></a>

### LayerUtility: String Condition

Workflow ID `LayerUtility: StringCondition` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: String Condition · wiring diagram](../docs-cn/art/node-158.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `condition` | `COMBO` | Dropdown |
| Required | `sub_string` | `STRING` | Text |
| Output 1 | `output` | `BOOLEAN` | Boolean |
| Output 2 | `string` | `STRING` | Text |

<a name="node-159"></a>

### LayerUtility: Switch Case

Workflow ID `LayerUtility: SwitchCase` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Switch Case · wiring diagram](../docs-cn/art/node-159.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `switch_condition` | `STRING` | Text |
| Required | `case_1` | `STRING` | Text |
| Required | `case_2` | `STRING` | Text |
| Required | `case_3` | `STRING` | Text |
| Required | `input_default` | `*` | Wildcard |
| Optional | `input_1` | `*` | Wildcard |
| Optional | `input_2` | `*` | Wildcard |
| Optional | `input_3` | `*` | Wildcard |
| Output 1 | `?` | `*` | Wildcard |

<a name="node-160"></a>

### LayerUtility: Text Preseter

Workflow ID `LayerUtility: TextPreseter` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Text Preseter · wiring diagram](../docs-cn/art/node-160.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `title` | `STRING` | Text |
| Required | `content` | `STRING` | Text |
| Optional | `text_preset` | `LS_TEXT_PRESET` | — |
| Output 1 | `text_preset` | `LS_TEXT_PRESET` | — |

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)
