# LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `LayerColor: Exposure`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: Exposure · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `exposure` | `INT` | -100 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-12"></a>

### LayerColor: Gamma

工作流标识 `LayerColor: Gamma`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: Gamma · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `gamma` | `FLOAT` | 0.1 ～ 10 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-13"></a>

### LayerColor: HSV

工作流标识 `LayerColor: HSV`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: HSV · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `H` | `INT` | -255 ～ 255 |
| 必填 | `S` | `INT` | -255 ～ 255 |
| 必填 | `V` | `INT` | -255 ～ 255 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-14"></a>

### LayerColor: LAB

工作流标识 `LayerColor: LAB`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: LAB · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `L` | `INT` | -255 ～ 255 |
| 必填 | `A` | `INT` | -255 ～ 255 |
| 必填 | `B` | `INT` | -255 ～ 255 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-15"></a>

### LayerColor: Levels

工作流标识 `LayerColor: Levels`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: Levels · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `channel` | `COMBO` | 下拉选项 |
| 必填 | `black_point` | `INT` | 0 ～ 255 |
| 必填 | `white_point` | `INT` | 0 ～ 255 |
| 必填 | `gray_point` | `FLOAT` | 0.01 ～ 9.99 |
| 必填 | `output_black_point` | `INT` | 0 ～ 255 |
| 必填 | `output_white_point` | `INT` | 0 ～ 255 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-16"></a>

### LayerColor: LUT Apply

工作流标识 `LayerColor: LUT Apply`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: LUT Apply · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `LUT` | `COMBO` | 下拉选项 |
| 必填 | `color_space` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `INT` | 0 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-17"></a>

### LayerColor: Negative

工作流标识 `LayerColor: Negative`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: Negative · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `negative_channel` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-18"></a>

### LayerColor: RGB

工作流标识 `LayerColor: RGB`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: RGB · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `R` | `INT` | -255 ～ 255 |
| 必填 | `G` | `INT` | -255 ～ 255 |
| 必填 | `B` | `INT` | -255 ～ 255 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-19"></a>

### LayerColor: YUV

工作流标识 `LayerColor: YUV`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: YUV · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `Y` | `INT` | -255 ～ 255 |
| 必填 | `U` | `INT` | -255 ～ 255 |
| 必填 | `V` | `INT` | -255 ～ 255 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-20"></a>

### LayerUtility: Color Name

工作流标识 `LayerUtility: ColorName`　·　菜单 `😺dzNodes/LayerColor`

![LayerUtility: Color Name · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color` | `STRING` | 文本 |
| 必填 | `palette` | `COMBO` | 下拉选项 |
| 输出 1 | `color_name` | `STRING` | 文本 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
