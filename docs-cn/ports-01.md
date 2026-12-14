# LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerColor: AutoAdjust](#node-1) | `LayerColor: AutoAdjust` | 8 / 0 | `IMAGE` |
| [LayerColor: AutoAdjust V2](#node-2) | `LayerColor: AutoAdjustV2` | 9 / 1 | `IMAGE` |
| [LayerColor: AutoBrightness](#node-3) | `LayerColor: AutoBrightness` | 3 / 1 | `IMAGE` |
| [LayerColor: Brightness &amp; Contrast](#node-4) | `LayerColor: Brightness & Contrast` | 4 / 0 | `IMAGE` |
| [LayerColor: Brightness Contrast V2](#node-5) | `LayerColor: BrightnessContrastV2` | 4 / 0 | `IMAGE` |
| [LayerColor: Color of Shadow &amp; Highlight](#node-6) | `LayerColor: Color of Shadow & Highlight` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorAdapter](#node-7) | `LayerColor: ColorAdapter` | 3 / 0 | `IMAGE` |
| [LayerColor: ColorBalance](#node-8) | `LayerColor: ColorBalance` | 4 / 0 | `IMAGE` |
| [LayerColor: Colorof Shadow Highlight V2](#node-9) | `LayerColor: ColorofShadowHighlightV2` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorTemperature](#node-10) | `LayerColor: ColorTemperature` | 2 / 0 | `IMAGE` |

<a name="node-1"></a>

### LayerColor: AutoAdjust

工作流标识 `LayerColor: AutoAdjust`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: AutoAdjust · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `INT` | 0 ～ 100 |
| 必填 | `brightness` | `INT` | -100 ～ 100 |
| 必填 | `contrast` | `INT` | -100 ～ 100 |
| 必填 | `saturation` | `INT` | -100 ～ 100 |
| 必填 | `red` | `INT` | -100 ～ 100 |
| 必填 | `green` | `INT` | -100 ～ 100 |
| 必填 | `blue` | `INT` | -100 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### LayerColor: AutoAdjust V2

工作流标识 `LayerColor: AutoAdjustV2`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: AutoAdjust V2 · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `INT` | 0 ～ 100 |
| 必填 | `brightness` | `INT` | -100 ～ 100 |
| 必填 | `contrast` | `INT` | -100 ～ 100 |
| 必填 | `saturation` | `INT` | -100 ～ 100 |
| 必填 | `red` | `INT` | -100 ～ 100 |
| 必填 | `green` | `INT` | -100 ～ 100 |
| 必填 | `blue` | `INT` | -100 ～ 100 |
| 必填 | `mode` | `COMBO` | `RGB` / `lum + sat` / `mono` / `luminance` / `saturation` |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### LayerColor: AutoBrightness

工作流标识 `LayerColor: AutoBrightness`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: AutoBrightness · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `INT` | 0 ～ 100 |
| 必填 | `saturation` | `INT` | -255 ～ 255 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-4"></a>

### LayerColor: Brightness &amp; Contrast

工作流标识 `LayerColor: Brightness & Contrast`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: Brightness & Contrast · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `contrast` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `saturation` | `FLOAT` | 0.0 ～ 3 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-5"></a>

### LayerColor: Brightness Contrast V2

工作流标识 `LayerColor: BrightnessContrastV2`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: Brightness Contrast V2 · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `contrast` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `saturation` | `FLOAT` | 0.0 ～ 3 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-6"></a>

### LayerColor: Color of Shadow &amp; Highlight

工作流标识 `LayerColor: Color of Shadow & Highlight`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: Color of Shadow & Highlight · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `shadow_brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `shadow_saturation` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `shadow_hue` | `INT` | -255 ～ 255 |
| 必填 | `shadow_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `shadow_range` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `highlight_brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `highlight_saturation` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `highlight_hue` | `INT` | -255 ～ 255 |
| 必填 | `highlight_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `highlight_range` | `FLOAT` | 0.01 ～ 0.99 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-7"></a>

### LayerColor: ColorAdapter

工作流标识 `LayerColor: ColorAdapter`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: ColorAdapter · 接线图](art/node-007.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `color_ref_image` | `IMAGE` | 图像批次 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-8"></a>

### LayerColor: ColorBalance

工作流标识 `LayerColor: ColorBalance`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: ColorBalance · 接线图](art/node-008.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `cyan_red` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `magenta_green` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `yellow_blue` | `FLOAT` | -1.0 ～ 1.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-9"></a>

### LayerColor: Colorof Shadow Highlight V2

工作流标识 `LayerColor: ColorofShadowHighlightV2`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: Colorof Shadow Highlight V2 · 接线图](art/node-009.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `shadow_brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `shadow_saturation` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `shadow_hue` | `INT` | -255 ～ 255 |
| 必填 | `shadow_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `shadow_range` | `FLOAT` | 0.01 ～ 0.99 |
| 必填 | `highlight_brightness` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `highlight_saturation` | `FLOAT` | 0.0 ～ 3 |
| 必填 | `highlight_hue` | `INT` | -255 ～ 255 |
| 必填 | `highlight_level_offset` | `INT` | -99 ～ 99 |
| 必填 | `highlight_range` | `FLOAT` | 0.01 ～ 0.99 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-10"></a>

### LayerColor: ColorTemperature

工作流标识 `LayerColor: ColorTemperature`　·　菜单 `😺dzNodes/LayerColor`

![LayerColor: ColorTemperature · 接线图](art/node-010.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `temperature` | `FLOAT` | -100 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.MD#catalog)　·　[下一页](ports-02.md)
