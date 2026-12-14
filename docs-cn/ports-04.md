# LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerFilter: HDR Effects](#node-31) | `LayerFilter: HDREffects` | 7 / 0 | `IMAGE` |
| [LayerFilter: LightLeak](#node-32) | `LayerFilter: LightLeak` | 6 / 0 | `IMAGE` |
| [LayerFilter: MotionBlur](#node-33) | `LayerFilter: MotionBlur` | 3 / 0 | `IMAGE` |
| [LayerFilter: Sharp &amp; Soft](#node-34) | `LayerFilter: Sharp & Soft` | 2 / 0 | `IMAGE` |
| [LayerFilter: SkinBeauty](#node-35) | `LayerFilter: SkinBeauty` | 4 / 0 | `IMAGE` · `MASK` |
| [LayerFilter: SoftLight](#node-36) | `LayerFilter: SoftLight` | 4 / 0 | `IMAGE` |
| [LayerFilter: WaterColor](#node-37) | `LayerFilter: WaterColor` | 3 / 0 | `IMAGE` |
| [LayerMask: BlendIf Mask](#node-38) | `LayerMask: BlendIf Mask` | 7 / 1 | `MASK` |
| [LayerMask: CreateGradientMask](#node-39) | `LayerMask: CreateGradientMask` | 6 / 1 | `MASK` |
| [LayerMask: DrawRoundedRectangle](#node-40) | `LayerMask: DrawRoundedRectangle` | 4 / 1 | `MASK` |

<a name="node-31"></a>

### LayerFilter: HDR Effects

工作流标识 `LayerFilter: HDREffects`　·　菜单 `😺dzNodes/LayerFilter`

![LayerFilter: HDR Effects · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `hdr_intensity` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `shadow_intensity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `highlight_intensity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `gamma_intensity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `contrast` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `enhance_color` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-32"></a>

### LayerFilter: LightLeak

工作流标识 `LayerFilter: LightLeak`　·　菜单 `😺dzNodes/LayerFilter`

![LayerFilter: LightLeak · 接线图](art/node-032.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `light` | `COMBO` | 下拉选项 |
| 必填 | `corner` | `COMBO` | 下拉选项 |
| 必填 | `hue` | `INT` | -255 ～ 255 |
| 必填 | `saturation` | `INT` | -255 ～ 255 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-33"></a>

### LayerFilter: MotionBlur

工作流标识 `LayerFilter: MotionBlur`　·　菜单 `😺dzNodes/LayerFilter`

![LayerFilter: MotionBlur · 接线图](art/node-033.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `angle` | `INT` | -90 ～ 90 |
| 必填 | `blur` | `INT` | 1 ～ 999 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-34"></a>

### LayerFilter: Sharp &amp; Soft

工作流标识 `LayerFilter: Sharp & Soft`　·　菜单 `😺dzNodes/LayerFilter`

![LayerFilter: Sharp & Soft · 接线图](art/node-034.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `enhance` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-35"></a>

### LayerFilter: SkinBeauty

工作流标识 `LayerFilter: SkinBeauty`　·　菜单 `😺dzNodes/LayerFilter`

![LayerFilter: SkinBeauty · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `smooth` | `INT` | 1 ～ 64 |
| 必填 | `threshold` | `INT` | -255 ～ 255 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `beauty_mask` | `MASK` | 遮罩 |

<a name="node-36"></a>

### LayerFilter: SoftLight

工作流标识 `LayerFilter: SoftLight`　·　菜单 `😺dzNodes/LayerFilter`

![LayerFilter: SoftLight · 接线图](art/node-036.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `soft` | `FLOAT` | 0.2 ～ 10 |
| 必填 | `threshold` | `INT` | -255 ～ 255 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-37"></a>

### LayerFilter: WaterColor

工作流标识 `LayerFilter: WaterColor`　·　菜单 `😺dzNodes/LayerFilter`

![LayerFilter: WaterColor · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `line_density` | `INT` | 1 ～ 100 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-38"></a>

### LayerMask: BlendIf Mask

工作流标识 `LayerMask: BlendIf Mask`　·　菜单 `😺dzNodes/LayerMask`

![LayerMask: BlendIf Mask · 接线图](art/node-038.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `blend_if` | `COMBO` | 下拉选项 |
| 必填 | `black_point` | `INT` | 0 ～ 254 |
| 必填 | `black_range` | `INT` | 0 ～ 255 |
| 必填 | `white_point` | `INT` | 1 ～ 255 |
| 必填 | `white_range` | `INT` | 0 ～ 255 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-39"></a>

### LayerMask: CreateGradientMask

工作流标识 `LayerMask: CreateGradientMask`　·　菜单 `😺dzNodes/LayerMask`

![LayerMask: CreateGradientMask · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 4 ～ 99999 |
| 必填 | `height` | `INT` | 4 ～ 99999 |
| 必填 | `gradient_side` | `COMBO` | 下拉选项 |
| 必填 | `gradient_scale` | `INT` | 1 ～ 9999 |
| 必填 | `gradient_offset` | `INT` | -9999 ～ 9999 |
| 必填 | `opacity` | `INT` | 0 ～ 100 |
| 可选 | `size_as` | `*` | 通配类型 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-40"></a>

### LayerMask: DrawRoundedRectangle

工作流标识 `LayerMask: DrawRoundedRectangle`　·　菜单 `😺dzNodes/LayerMask`

![LayerMask: DrawRoundedRectangle · 接线图](art/node-040.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `rounded_rect_radius` | `INT` | 0 ～ 100 |
| 必填 | `anti_aliasing` | `INT` | 0 ～ 16 |
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 可选 | `size_as` | `*` | 通配类型 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
