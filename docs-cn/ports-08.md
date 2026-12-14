# LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerStyle: DropShadow](#node-71) | `LayerStyle: DropShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V2](#node-72) | `LayerStyle: DropShadow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V3](#node-73) | `LayerStyle: DropShadow V3` | 9 / 2 | `IMAGE` |
| [LayerStyle: Gradient Map](#node-74) | `LayerStyle: Gradient Map` | 6 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay](#node-75) | `LayerStyle: GradientOverlay` | 10 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay V2](#node-76) | `LayerStyle: GradientOverlay V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow](#node-77) | `LayerStyle: InnerGlow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow V2](#node-78) | `LayerStyle: InnerGlow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow](#node-79) | `LayerStyle: InnerShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow V2](#node-80) | `LayerStyle: InnerShadow V2` | 10 / 1 | `IMAGE` |

<a name="node-71"></a>

### LayerStyle: DropShadow

工作流标识 `LayerStyle: DropShadow`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: DropShadow · 接线图](art/node-071.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-72"></a>

### LayerStyle: DropShadow V2

工作流标识 `LayerStyle: DropShadow V2`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: DropShadow V2 · 接线图](art/node-072.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-73"></a>

### LayerStyle: DropShadow V3

工作流标识 `LayerStyle: DropShadow V3`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: DropShadow V3 · 接线图](art/node-073.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 1000 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `background_image` | `IMAGE` | 图像批次 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-74"></a>

### LayerStyle: Gradient Map

工作流标识 `LayerStyle: Gradient Map`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: Gradient Map · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `start_color` | `STRING` | 文本 |
| 必填 | `mid_color` | `STRING` | 文本 |
| 必填 | `end_color` | `STRING` | 文本 |
| 必填 | `mid_point` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `gradient` | `IMAGE` | 图像批次 |

<a name="node-75"></a>

### LayerStyle: GradientOverlay

工作流标识 `LayerStyle: GradientOverlay`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: GradientOverlay · 接线图](art/node-075.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `start_color` | `STRING` | 文本 |
| 必填 | `start_alpha` | `INT` | 0 ～ 255 |
| 必填 | `end_color` | `STRING` | 文本 |
| 必填 | `end_alpha` | `INT` | 0 ～ 255 |
| 必填 | `angle` | `INT` | -180 ～ 180 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-76"></a>

### LayerStyle: GradientOverlay V2

工作流标识 `LayerStyle: GradientOverlay V2`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: GradientOverlay V2 · 接线图](art/node-076.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `start_color` | `STRING` | 文本 |
| 必填 | `start_alpha` | `INT` | 0 ～ 255 |
| 必填 | `end_color` | `STRING` | 文本 |
| 必填 | `end_alpha` | `INT` | 0 ～ 255 |
| 必填 | `angle` | `INT` | -180 ～ 180 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-77"></a>

### LayerStyle: InnerGlow

工作流标识 `LayerStyle: InnerGlow`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: InnerGlow · 接线图](art/node-077.svg)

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

<a name="node-78"></a>

### LayerStyle: InnerGlow V2

工作流标识 `LayerStyle: InnerGlow V2`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: InnerGlow V2 · 接线图](art/node-078.svg)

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

<a name="node-79"></a>

### LayerStyle: InnerShadow

工作流标识 `LayerStyle: InnerShadow`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: InnerShadow · 接线图](art/node-079.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-80"></a>

### LayerStyle: InnerShadow V2

工作流标识 `LayerStyle: InnerShadow V2`　·　菜单 `😺dzNodes/LayerStyle`

![LayerStyle: InnerShadow V2 · 接线图](art/node-080.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_image` | `IMAGE` | 图像批次 |
| 必填 | `layer_image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 必填 | `distance_x` | `INT` | -9999 ～ 9999 |
| 必填 | `distance_y` | `INT` | -9999 ～ 9999 |
| 必填 | `grow` | `INT` | -9999 ～ 9999 |
| 必填 | `blur` | `INT` | 0 ～ 100 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 可选 | `layer_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
