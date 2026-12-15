# LayerStyle · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerColor: Exposure](#node-11) | `LayerColor: Exposure` | 2 / 0 | `IMAGE` |
| [LayerColor: Gamma](#node-12) | `LayerColor: Gamma` | 2 / 0 | `IMAGE` |
| [LayerColor: HSV](#node-13) | `LayerColor: HSV` | 4 / 0 | `IMAGE` |
| [LayerColor: LAB](#node-14) | `LayerColor: LAB` | 4 / 0 | `IMAGE` |
| [LayerColor: Levels](#node-15) | `LayerColor: Levels` | 7 / 0 | `IMAGE` |
| [LayerColor: LUT Apply](#node-16) | `LayerColor: LUT Apply` | 4 / 0 | `IMAGE` |
| [LayerColor: Negative](#node-17) | `LayerColor: Negative` | 2 / 0 | `IMAGE` |
| [LayerColor: RGB](#node-18) | `LayerColor: RGB` | 4 / 0 | `IMAGE` |
| [LayerColor: YUV](#node-19) | `LayerColor: YUV` | 4 / 0 | `IMAGE` |
| [LayerUtility: Color Name](#node-20) | `LayerUtility: ColorName` | 2 / 0 | `STRING` |

<a name="node-11"></a>

### LayerColor: Exposure

Workflow ID `LayerColor: Exposure` · Menu `😺dzNodes/LayerColor`

![LayerColor: Exposure · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `exposure` | `INT` | -100 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-12"></a>

### LayerColor: Gamma

Workflow ID `LayerColor: Gamma` · Menu `😺dzNodes/LayerColor`

![LayerColor: Gamma · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `gamma` | `FLOAT` | 0.1 to 10 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-13"></a>

### LayerColor: HSV

Workflow ID `LayerColor: HSV` · Menu `😺dzNodes/LayerColor`

![LayerColor: HSV · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `H` | `INT` | -255 to 255 |
| Required | `S` | `INT` | -255 to 255 |
| Required | `V` | `INT` | -255 to 255 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-14"></a>

### LayerColor: LAB

Workflow ID `LayerColor: LAB` · Menu `😺dzNodes/LayerColor`

![LayerColor: LAB · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `L` | `INT` | -255 to 255 |
| Required | `A` | `INT` | -255 to 255 |
| Required | `B` | `INT` | -255 to 255 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-15"></a>

### LayerColor: Levels

Workflow ID `LayerColor: Levels` · Menu `😺dzNodes/LayerColor`

![LayerColor: Levels · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `channel` | `COMBO` | Dropdown |
| Required | `black_point` | `INT` | 0 to 255 |
| Required | `white_point` | `INT` | 0 to 255 |
| Required | `gray_point` | `FLOAT` | 0.01 to 9.99 |
| Required | `output_black_point` | `INT` | 0 to 255 |
| Required | `output_white_point` | `INT` | 0 to 255 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-16"></a>

### LayerColor: LUT Apply

Workflow ID `LayerColor: LUT Apply` · Menu `😺dzNodes/LayerColor`

![LayerColor: LUT Apply · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `LUT` | `COMBO` | Dropdown |
| Required | `color_space` | `COMBO` | Dropdown |
| Required | `strength` | `INT` | 0 to 100 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-17"></a>

### LayerColor: Negative

Workflow ID `LayerColor: Negative` · Menu `😺dzNodes/LayerColor`

![LayerColor: Negative · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `negative_channel` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-18"></a>

### LayerColor: RGB

Workflow ID `LayerColor: RGB` · Menu `😺dzNodes/LayerColor`

![LayerColor: RGB · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `R` | `INT` | -255 to 255 |
| Required | `G` | `INT` | -255 to 255 |
| Required | `B` | `INT` | -255 to 255 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-19"></a>

### LayerColor: YUV

Workflow ID `LayerColor: YUV` · Menu `😺dzNodes/LayerColor`

![LayerColor: YUV · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `Y` | `INT` | -255 to 255 |
| Required | `U` | `INT` | -255 to 255 |
| Required | `V` | `INT` | -255 to 255 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-20"></a>

### LayerUtility: Color Name

Workflow ID `LayerUtility: ColorName` · Menu `😺dzNodes/LayerColor`

![LayerUtility: Color Name · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color` | `STRING` | Text |
| Required | `palette` | `COMBO` | Dropdown |
| Output 1 | `color_name` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
