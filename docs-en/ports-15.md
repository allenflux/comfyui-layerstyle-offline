# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: Boolean Operator V2](#node-141) | `LayerUtility: BooleanOperatorV2` | 3 / 2 | `BOOLEAN` · `STRING` |
| [LayerUtility: Choice Text Preset](#node-142) | `LayerUtility: ChoiceTextPreset` | 5 / 0 | `STRING` |
| [LayerUtility: Float](#node-143) | `LayerUtility: Float` | 1 / 0 | `FLOAT` · `STRING` |
| [LayerUtility: Gray Value](#node-144) | `LayerUtility: GrayValue` | 1 / 0 | `INT` |
| [LayerUtility: HSV Value](#node-145) | `LayerUtility: HSV Value` | 1 / 0 | `INT` |
| [LayerUtility: If](#node-146) | `LayerUtility: If ` (includes one trailing space) | 3 / 0 | `*` |
| [LayerUtility: Image Batch To List(Multi)](#node-147) | `LayerUtility: ImageBatchToList` | 2 / 0 | `IMAGE` |
| [LayerUtility: Image List To Batch(Multi)](#node-148) | `LayerUtility: ImageListToBatch` | 1 / 0 | `IMAGE` |
| [LayerUtility: Integer](#node-149) | `LayerUtility: Integer` | 1 / 0 | `INT` · `STRING` |
| [LayerUtility: Number Calculator](#node-150) | `LayerUtility: NumberCalculator` | 3 / 0 | `INT` · `FLOAT` |

<a name="node-141"></a>

### LayerUtility: Boolean Operator V2

Workflow ID `LayerUtility: BooleanOperatorV2` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Boolean Operator V2 · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `a_value` | `STRING` | Text |
| Required | `b_value` | `STRING` | Text |
| Required | `operator` | `COMBO` | Dropdown |
| Optional | `a` | `*` | Wildcard |
| Optional | `b` | `*` | Wildcard |
| Output 1 | `output` | `BOOLEAN` | Boolean |
| Output 2 | `string` | `STRING` | Text |

<a name="node-142"></a>

### LayerUtility: Choice Text Preset

Workflow ID `LayerUtility: ChoiceTextPreset` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Choice Text Preset · wiring diagram](../docs-cn/art/node-142.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text_preset` | `LS_TEXT_PRESET` | — |
| Required | `choice_title` | `STRING` | Text |
| Required | `random_choice` | `BOOLEAN` | Boolean |
| Required | `default` | `INT` | 0 to 10000.0 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `title` | `STRING` | Text |
| Output 2 | `content` | `STRING` | Text |

<a name="node-143"></a>

### LayerUtility: Float

Workflow ID `LayerUtility: Float` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Float · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `float_value` | `FLOAT` | Float |
| Output 1 | `float` | `FLOAT` | Float |
| Output 2 | `string` | `STRING` | Text |

<a name="node-144"></a>

### LayerUtility: Gray Value

Workflow ID `LayerUtility: GrayValue` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Gray Value · wiring diagram](../docs-cn/art/node-144.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color_value` | `*` | Wildcard |
| Output 1 | `gray(256_level)` | `INT` | Integer |
| Output 2 | `gray(100_level)` | `INT` | Integer |

<a name="node-145"></a>

### LayerUtility: HSV Value

Workflow ID `LayerUtility: HSV Value` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: HSV Value · wiring diagram](../docs-cn/art/node-145.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color_value` | `*` | Wildcard |
| Output 1 | `H` | `INT` | Integer |
| Output 2 | `S` | `INT` | Integer |
| Output 3 | `V` | `INT` | Integer |

<a name="node-146"></a>

### LayerUtility: If

Workflow ID `LayerUtility: If ` (includes one trailing space) · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: If · wiring diagram](../docs-cn/art/node-146.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `if_condition` | `*` | Wildcard |
| Required | `when_TRUE` | `*` | Wildcard |
| Required | `when_FALSE` | `*` | Wildcard |
| Output 1 | `?` | `*` | Wildcard |

<a name="node-147"></a>

### LayerUtility: Image Batch To List(Multi)

Workflow ID `LayerUtility: ImageBatchToList` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Image Batch To List(Multi) · wiring diagram](../docs-cn/art/node-147.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `batch_size` | `INT` | 1 to 64 |
| Output 1 | `image` | `IMAGE` | List |

<a name="node-148"></a>

### LayerUtility: Image List To Batch(Multi)

Workflow ID `LayerUtility: ImageListToBatch` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Image List To Batch(Multi) · wiring diagram](../docs-cn/art/node-148.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-149"></a>

### LayerUtility: Integer

Workflow ID `LayerUtility: Integer` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Integer · wiring diagram](../docs-cn/art/node-149.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `int_value` | `INT` | Integer |
| Output 1 | `int` | `INT` | Integer |
| Output 2 | `string` | `STRING` | Text |

<a name="node-150"></a>

### LayerUtility: Number Calculator

Workflow ID `LayerUtility: NumberCalculator` · Menu `😺dzNodes/LayerUtility/Data`

![LayerUtility: Number Calculator · wiring diagram](../docs-cn/art/node-150.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `a` | `*` | Wildcard |
| Required | `b` | `*` | Wildcard |
| Required | `operator` | `COMBO` | Dropdown |
| Output 1 | `int` | `INT` | Integer |
| Output 2 | `float` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)
