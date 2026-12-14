<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="LayerStyle · 调整前景和背景色调并按遮罩合成"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/058-layer-negative.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

用图层和遮罩组织图像合成，并对亮度、对比度、色温和高光阴影分别调色。适合先调整前景与背景的色调，再完成叠加。

## 使用示例

![准备前景和背景 → 匹配色温与亮度 → 用遮罩控制图层范围 → 合成并检查边缘](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **2.0.47**　·　**171** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-layerstyle-offline@2.0.47 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **LayerColor: AutoAdjust**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerColor: AutoAdjust](docs-cn/ports-01.md#node-1) | `LayerColor: AutoAdjust` | 8 / 0 | `IMAGE` |
| [LayerColor: AutoAdjust V2](docs-cn/ports-01.md#node-2) | `LayerColor: AutoAdjustV2` | 9 / 1 | `IMAGE` |
| [LayerColor: AutoBrightness](docs-cn/ports-01.md#node-3) | `LayerColor: AutoBrightness` | 3 / 1 | `IMAGE` |
| [LayerColor: Brightness &amp; Contrast](docs-cn/ports-01.md#node-4) | `LayerColor: Brightness & Contrast` | 4 / 0 | `IMAGE` |
| [LayerColor: Brightness Contrast V2](docs-cn/ports-01.md#node-5) | `LayerColor: BrightnessContrastV2` | 4 / 0 | `IMAGE` |
| [LayerColor: Color of Shadow &amp; Highlight](docs-cn/ports-01.md#node-6) | `LayerColor: Color of Shadow & Highlight` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorAdapter](docs-cn/ports-01.md#node-7) | `LayerColor: ColorAdapter` | 3 / 0 | `IMAGE` |
| [LayerColor: ColorBalance](docs-cn/ports-01.md#node-8) | `LayerColor: ColorBalance` | 4 / 0 | `IMAGE` |
| [LayerColor: Colorof Shadow Highlight V2](docs-cn/ports-01.md#node-9) | `LayerColor: ColorofShadowHighlightV2` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorTemperature](docs-cn/ports-01.md#node-10) | `LayerColor: ColorTemperature` | 2 / 0 | `IMAGE` |
| [LayerColor: Exposure](docs-cn/ports-02.md#node-11) | `LayerColor: Exposure` | 2 / 0 | `IMAGE` |
| [LayerColor: Gamma](docs-cn/ports-02.md#node-12) | `LayerColor: Gamma` | 2 / 0 | `IMAGE` |
| [LayerColor: HSV](docs-cn/ports-02.md#node-13) | `LayerColor: HSV` | 4 / 0 | `IMAGE` |
| [LayerColor: LAB](docs-cn/ports-02.md#node-14) | `LayerColor: LAB` | 4 / 0 | `IMAGE` |
| [LayerColor: Levels](docs-cn/ports-02.md#node-15) | `LayerColor: Levels` | 7 / 0 | `IMAGE` |
| [LayerColor: LUT Apply](docs-cn/ports-02.md#node-16) | `LayerColor: LUT Apply` | 4 / 0 | `IMAGE` |
| [LayerColor: Negative](docs-cn/ports-02.md#node-17) | `LayerColor: Negative` | 2 / 0 | `IMAGE` |
| [LayerColor: RGB](docs-cn/ports-02.md#node-18) | `LayerColor: RGB` | 4 / 0 | `IMAGE` |
| [LayerColor: YUV](docs-cn/ports-02.md#node-19) | `LayerColor: YUV` | 4 / 0 | `IMAGE` |
| [LayerUtility: Color Name](docs-cn/ports-02.md#node-20) | `LayerUtility: ColorName` | 2 / 0 | `STRING` |
| [LayerUtility: Name To Color](docs-cn/ports-03.md#node-21) | `LayerUtility: NameToColor` | 7 / 1 | `IMAGE` · `STRING` |
| [LayerFilter: Add Grain](docs-cn/ports-03.md#node-22) | `LayerFilter: AddGrain` | 4 / 0 | `IMAGE` |
| [LayerFilter: ChannelShake](docs-cn/ports-03.md#node-23) | `LayerFilter: ChannelShake` | 4 / 0 | `IMAGE` |
| [LayerFilter: ColorMap](docs-cn/ports-03.md#node-24) | `LayerFilter: ColorMap` | 3 / 0 | `IMAGE` |
| [LayerFilter: Distort Displace](docs-cn/ports-03.md#node-25) | `LayerFilter: DistortDisplace` | 9 / 1 | `IMAGE` |
| [LayerFilter: Film](docs-cn/ports-03.md#node-26) | `LayerFilter: Film` | 13 / 1 | `IMAGE` |
| [LayerFilter: Film V2](docs-cn/ports-03.md#node-27) | `LayerFilter: FilmV2` | 14 / 1 | `IMAGE` |
| [LayerFilter: Gaussian Blur V2](docs-cn/ports-03.md#node-28) | `LayerFilter: GaussianBlurV2` | 2 / 0 | `IMAGE` |
| [LayerFilter: GaussianBlur](docs-cn/ports-03.md#node-29) | `LayerFilter: GaussianBlur` | 2 / 0 | `IMAGE` |
| [LayerFilter: HalfTone](docs-cn/ports-03.md#node-30) | `LayerFilter: HalfTone` | 7 / 1 | `IMAGE` |
| [LayerFilter: HDR Effects](docs-cn/ports-04.md#node-31) | `LayerFilter: HDREffects` | 7 / 0 | `IMAGE` |
| [LayerFilter: LightLeak](docs-cn/ports-04.md#node-32) | `LayerFilter: LightLeak` | 6 / 0 | `IMAGE` |
| [LayerFilter: MotionBlur](docs-cn/ports-04.md#node-33) | `LayerFilter: MotionBlur` | 3 / 0 | `IMAGE` |
| [LayerFilter: Sharp &amp; Soft](docs-cn/ports-04.md#node-34) | `LayerFilter: Sharp & Soft` | 2 / 0 | `IMAGE` |
| [LayerFilter: SkinBeauty](docs-cn/ports-04.md#node-35) | `LayerFilter: SkinBeauty` | 4 / 0 | `IMAGE` · `MASK` |
| [LayerFilter: SoftLight](docs-cn/ports-04.md#node-36) | `LayerFilter: SoftLight` | 4 / 0 | `IMAGE` |
| [LayerFilter: WaterColor](docs-cn/ports-04.md#node-37) | `LayerFilter: WaterColor` | 3 / 0 | `IMAGE` |
| [LayerMask: BlendIf Mask](docs-cn/ports-04.md#node-38) | `LayerMask: BlendIf Mask` | 7 / 1 | `MASK` |
| [LayerMask: CreateGradientMask](docs-cn/ports-04.md#node-39) | `LayerMask: CreateGradientMask` | 6 / 1 | `MASK` |
| [LayerMask: DrawRoundedRectangle](docs-cn/ports-04.md#node-40) | `LayerMask: DrawRoundedRectangle` | 4 / 1 | `MASK` |
| [LayerMask: Image To Mask](docs-cn/ports-05.md#node-41) | `LayerMask: ImageToMask` | 6 / 1 | `MASK` |
| [LayerMask: Load Segformer Model](docs-cn/ports-05.md#node-42) | `LayerMask: LoadSegformerModel` | 2 / 0 | `LS_SEGFORMER_MODEL` |
| [LayerMask: Mask Box Detect](docs-cn/ports-05.md#node-43) | `LayerMask: MaskBoxDetect` | 5 / 0 | `IMAGE` · `FLOAT` · `INT` … |
| [LayerMask: Mask Box Extend](docs-cn/ports-05.md#node-44) | `LayerMask: MaskBoxExtend` | 6 / 0 | `MASK` · `FLOAT` · `INT` … |
| [LayerMask: Mask by Color](docs-cn/ports-05.md#node-45) | `LayerMask: MaskByColor` | 7 / 1 | `MASK` |
| [LayerMask: Mask Grain](docs-cn/ports-05.md#node-46) | `LayerMask: MaskGrain` | 3 / 0 | `MASK` |
| [LayerMask: MaskEdgeShrink](docs-cn/ports-05.md#node-47) | `LayerMask: MaskEdgeShrink` | 6 / 0 | `MASK` |
| [LayerMask: MaskEdgeUltraDetail](docs-cn/ports-05.md#node-48) | `LayerMask: MaskEdgeUltraDetail` | 9 / 0 | `IMAGE` · `MASK` |
| [LayerMask: MaskEdgeUltraDetail V2](docs-cn/ports-05.md#node-49) | `LayerMask: MaskEdgeUltraDetail V2` | 12 / 0 | `IMAGE` · `MASK` |
| [LayerMask: MaskEdgeUltraDetail V3](docs-cn/ports-05.md#node-50) | `LayerMask: MaskEdgeUltraDetail V3` | 16 / 1 | `IMAGE` · `MASK` |
| [LayerMask: MaskGradient](docs-cn/ports-06.md#node-51) | `LayerMask: MaskGradient` | 6 / 0 | `MASK` |
| [LayerMask: MaskGrow](docs-cn/ports-06.md#node-52) | `LayerMask: MaskGrow` | 4 / 0 | `MASK` |
| [LayerMask: MaskInvert](docs-cn/ports-06.md#node-53) | `LayerMask: MaskInvert` | 1 / 0 | `MASK` |
| [LayerMask: MaskMotionBlur](docs-cn/ports-06.md#node-54) | `LayerMask: MaskMotionBlur` | 4 / 0 | `MASK` |
| [LayerMask: MaskPreview](docs-cn/ports-06.md#node-55) | `LayerMask: MaskPreview` | 1 / 0 | `IMAGE` |
| [LayerMask: MaskStroke](docs-cn/ports-06.md#node-56) | `LayerMask: MaskStroke` | 5 / 0 | `MASK` |
| [LayerMask: PixelSpread](docs-cn/ports-06.md#node-57) | `LayerMask: PixelSpread` | 3 / 1 | `IMAGE` |
| [LayerMask: RemBgUltra](docs-cn/ports-06.md#node-58) | `LayerMask: RemBgUltra` | 5 / 0 | `IMAGE` · `MASK` |
| [LayerMask: RmBgUltra V2](docs-cn/ports-06.md#node-59) | `LayerMask: RmBgUltra V2` | 9 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Segformer B2 Clothes Ultra](docs-cn/ports-06.md#node-60) | `LayerMask: SegformerB2ClothesUltra` | 25 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Segformer Clothes Pipeline](docs-cn/ports-07.md#node-61) | `LayerMask: SegformerClothesPipelineLoader` | 18 / 0 | `SegPipeline` |
| [LayerMask: Segformer Clothes Setting](docs-cn/ports-07.md#node-62) | `LayerMask: SegformerClothesSetting` | 17 / 0 | `LS_SEGFORMER_SETTING` |
| [LayerMask: Segformer Fashion Pipeline](docs-cn/ports-07.md#node-63) | `LayerMask: SegformerFashionPipelineLoader` | 47 / 0 | `SegPipeline` |
| [LayerMask: Segformer Fashion Setting](docs-cn/ports-07.md#node-64) | `LayerMask: SegformerFashionSetting` | 46 / 0 | `LS_SEGFORMER_SETTING` |
| [LayerMask: Segformer Ultra V2](docs-cn/ports-07.md#node-65) | `LayerMask: SegformerUltraV2` | 10 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Segformer Ultra V3](docs-cn/ports-07.md#node-66) | `LayerMask: SegformerUltraV3` | 10 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Shadow &amp; Highlight Mask](docs-cn/ports-07.md#node-67) | `LayerMask: Shadow & Highlight Mask` | 5 / 1 | `MASK` |
| [LayerMask: Shadow Highlight Mask V2](docs-cn/ports-07.md#node-68) | `LayerMask: ShadowHighlightMaskV2` | 5 / 1 | `MASK` |
| [LayerStyle: ColorOverlay](docs-cn/ports-07.md#node-69) | `LayerStyle: ColorOverlay` | 6 / 1 | `IMAGE` |
| [LayerStyle: ColorOverlay V2](docs-cn/ports-07.md#node-70) | `LayerStyle: ColorOverlay V2` | 6 / 1 | `IMAGE` |
| [LayerStyle: DropShadow](docs-cn/ports-08.md#node-71) | `LayerStyle: DropShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V2](docs-cn/ports-08.md#node-72) | `LayerStyle: DropShadow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V3](docs-cn/ports-08.md#node-73) | `LayerStyle: DropShadow V3` | 9 / 2 | `IMAGE` |
| [LayerStyle: Gradient Map](docs-cn/ports-08.md#node-74) | `LayerStyle: Gradient Map` | 6 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay](docs-cn/ports-08.md#node-75) | `LayerStyle: GradientOverlay` | 10 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay V2](docs-cn/ports-08.md#node-76) | `LayerStyle: GradientOverlay V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow](docs-cn/ports-08.md#node-77) | `LayerStyle: InnerGlow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow V2](docs-cn/ports-08.md#node-78) | `LayerStyle: InnerGlow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow](docs-cn/ports-08.md#node-79) | `LayerStyle: InnerShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow V2](docs-cn/ports-08.md#node-80) | `LayerStyle: InnerShadow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: OuterGlow](docs-cn/ports-09.md#node-81) | `LayerStyle: OuterGlow` | 10 / 1 | `IMAGE` |
| [LayerStyle: OuterGlow V2](docs-cn/ports-09.md#node-82) | `LayerStyle: OuterGlow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: Stroke](docs-cn/ports-09.md#node-83) | `LayerStyle: Stroke` | 9 / 1 | `IMAGE` |
| [LayerStyle: Stroke V2](docs-cn/ports-09.md#node-84) | `LayerStyle: Stroke V2` | 9 / 1 | `IMAGE` |
| [LayerUtility: Check Mask](docs-cn/ports-09.md#node-85) | `LayerUtility: CheckMask` | 3 / 0 | `BOOLEAN` |
| [LayerUtility: Check Mask V2](docs-cn/ports-09.md#node-86) | `LayerUtility: CheckMaskV2` | 4 / 0 | `BOOLEAN` |
| [LayerUtility: ColorImage](docs-cn/ports-09.md#node-87) | `LayerUtility: ColorImage` | 3 / 0 | `IMAGE` |
| [LayerUtility: ColorImage V2](docs-cn/ports-09.md#node-88) | `LayerUtility: ColorImage V2` | 4 / 1 | `IMAGE` |
| [LayerUtility: ColorPicker](docs-cn/ports-09.md#node-89) | `LayerUtility: ColorPicker` | 2 / 0 | `STRING` |
| [LayerUtility: CropBoxResolve](docs-cn/ports-09.md#node-90) | `LayerUtility: CropBoxResolve` | 1 / 0 | `INT` |
| [LayerUtility: CropByMask](docs-cn/ports-10.md#node-91) | `LayerUtility: CropByMask` | 8 / 0 | `IMAGE` · `MASK` · `BOX` |
| [LayerUtility: CropByMask V2](docs-cn/ports-10.md#node-92) | `LayerUtility: CropByMask V2` | 9 / 1 | `IMAGE` · `MASK` · `BOX` |
| [LayerUtility: CropByMask V3](docs-cn/ports-10.md#node-93) | `LayerUtility: CropByMask V3` | 9 / 1 | `IMAGE` · `MASK` · `BOX` |
| [LayerUtility: ExtendCanvas](docs-cn/ports-10.md#node-94) | `LayerUtility: ExtendCanvas` | 7 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ExtendCanvas V2](docs-cn/ports-10.md#node-95) | `LayerUtility: ExtendCanvasV2` | 7 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: Flux Kontext Image Scale](docs-cn/ports-10.md#node-96) | `LayerUtility: FluxKontextImageScale` | 2 / 0 | `IMAGE` |
| [LayerUtility: Get Main Colors](docs-cn/ports-10.md#node-97) | `LayerUtility: GetMainColors` | 2 / 0 | `IMAGE` · `STRING` |
| [LayerUtility: Get Main Colors V2](docs-cn/ports-10.md#node-98) | `LayerUtility: GetMainColorsV2` | 2 / 0 | `IMAGE` · `STRING` |
| [LayerUtility: GetImageSize](docs-cn/ports-10.md#node-99) | `LayerUtility: GetImageSize` | 1 / 0 | `INT` · `BOX` |
| [LayerUtility: GradientImage](docs-cn/ports-10.md#node-100) | `LayerUtility: GradientImage` | 5 / 0 | `IMAGE` |
| [LayerUtility: GradientImage V2](docs-cn/ports-11.md#node-101) | `LayerUtility: GradientImage V2` | 6 / 1 | `IMAGE` |
| [LayerUtility: H/L Frequency Detail Restore](docs-cn/ports-11.md#node-102) | `LayerUtility: HLFrequencyDetailRestore` | 5 / 1 | `IMAGE` |
| [LayerUtility: IC Mask](docs-cn/ports-11.md#node-103) | `LayerUtility: ICMask` | 4 / 3 | `IMAGE` · `MASK` · `ICMASK_DATA` |
| [LayerUtility: IC Mask Crop Back](docs-cn/ports-11.md#node-104) | `LayerUtility: ICMaskCropBack` | 2 / 0 | `IMAGE` |
| [LayerUtility: Image Composite Handle Mask](docs-cn/ports-11.md#node-105) | `LayerUtility: ImageCompositeHandleMask` | 21 / 1 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: Image Mask Scale As](docs-cn/ports-11.md#node-106) | `LayerUtility: ImageMaskScaleAs` | 3 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: Image Mask Scale As V2](docs-cn/ports-11.md#node-107) | `LayerUtility: ImageMaskScaleAsV2` | 4 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: Image Reel](docs-cn/ports-11.md#node-108) | `LayerUtility: ImageReel` | 7 / 3 | `Reel` |
| [LayerUtility: Image Reel Composit](docs-cn/ports-11.md#node-109) | `LayerUtility: ImageReelComposit` | 5 / 3 | `IMAGE` |
| [LayerUtility: ImageBlend](docs-cn/ports-11.md#node-110) | `LayerUtility: ImageBlend` | 5 / 1 | `IMAGE` |
| [LayerUtility: ImageBlend V2](docs-cn/ports-12.md#node-111) | `LayerUtility: ImageBlend V2` | 5 / 1 | `IMAGE` |
| [LayerUtility: ImageBlendAdvance](docs-cn/ports-12.md#node-112) | `LayerUtility: ImageBlendAdvance` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageBlendAdvance V2](docs-cn/ports-12.md#node-113) | `LayerUtility: ImageBlendAdvance V2` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageBlendAdvance V3](docs-cn/ports-12.md#node-114) | `LayerUtility: ImageBlendAdvance V3` | 12 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: ImageChannelMerge](docs-cn/ports-12.md#node-115) | `LayerUtility: ImageChannelMerge` | 4 / 1 | `IMAGE` |
| [LayerUtility: ImageChannelSplit](docs-cn/ports-12.md#node-116) | `LayerUtility: ImageChannelSplit` | 2 / 0 | `IMAGE` |
| [LayerUtility: ImageCombineAlpha](docs-cn/ports-12.md#node-117) | `LayerUtility: ImageCombineAlpha` | 2 / 0 | `IMAGE` |
| [LayerUtility: ImageHub](docs-cn/ports-12.md#node-118) | `LayerUtility: ImageHub` | 2 / 18 | `IMAGE` · `MASK` |
| [LayerUtility: ImageOpacity](docs-cn/ports-12.md#node-119) | `LayerUtility: ImageOpacity` | 3 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageRemoveAlpha](docs-cn/ports-12.md#node-120) | `LayerUtility: ImageRemoveAlpha` | 3 / 1 | `IMAGE` |
| [LayerUtility: ImageScaleByAspectRatio](docs-cn/ports-13.md#node-121) | `LayerUtility: ImageScaleByAspectRatio` | 8 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageScaleByAspectRatio V2](docs-cn/ports-13.md#node-122) | `LayerUtility: ImageScaleByAspectRatio V2` | 9 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageScaleRestore](docs-cn/ports-13.md#node-123) | `LayerUtility: ImageScaleRestore` | 5 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageScaleRestore V2](docs-cn/ports-13.md#node-124) | `LayerUtility: ImageScaleRestore V2` | 5 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageShift](docs-cn/ports-13.md#node-125) | `LayerUtility: ImageShift` | 7 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: LayerImageTransform](docs-cn/ports-13.md#node-126) | `LayerUtility: LayerImageTransform` | 9 / 0 | `IMAGE` |
| [LayerUtility: LayerMaskTransform](docs-cn/ports-13.md#node-127) | `LayerUtility: LayerMaskTransform` | 9 / 0 | `MASK` |
| [LayerUtility: Load VQA Model](docs-cn/ports-13.md#node-128) | `LayerUtility: LoadVQAModel` | 3 / 0 | `VQA_MODEL` |
| [LayerUtility: Nano Banana Image Scale](docs-cn/ports-13.md#node-129) | `LayerUtility: NanoBananaImageScale` | 2 / 0 | `IMAGE` |
| [LayerUtility: Pad Image Batch to 8n+1](docs-cn/ports-13.md#node-130) | `LayerUtility: Pad Image Batch to 8n+1` | 3 / 0 | `IMAGE` · `INT` |
| [LayerUtility: Restore Pad Image Batch](docs-cn/ports-14.md#node-131) | `LayerUtility: Restore Pad Image Batch` | 2 / 0 | `IMAGE` |
| [LayerUtility: RestoreCropBox](docs-cn/ports-14.md#node-132) | `LayerUtility: RestoreCropBox` | 4 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: RoundedRectangle](docs-cn/ports-14.md#node-133) | `LayerUtility: RoundedRectangle` | 12 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: SimpleTextImage](docs-cn/ports-14.md#node-134) | `LayerUtility: SimpleTextImage` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: TextImage](docs-cn/ports-14.md#node-135) | `LayerUtility: TextImage` | 14 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: TextImage V2](docs-cn/ports-14.md#node-136) | `LayerUtility: TextImage V2` | 14 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: VQA Prompt](docs-cn/ports-14.md#node-137) | `LayerUtility: VQAPrompt` | 3 / 0 | `STRING` |
| [LayerUtility: Any Rerouter](docs-cn/ports-14.md#node-138) | `LayerUtility: AnyRerouter` | 1 / 0 | `*` |
| [LayerUtility: Boolean](docs-cn/ports-14.md#node-139) | `LayerUtility: Boolean` | 1 / 0 | `BOOLEAN` · `STRING` |
| [LayerUtility: Boolean Operator](docs-cn/ports-14.md#node-140) | `LayerUtility: BooleanOperator` | 3 / 0 | `BOOLEAN` |
| [LayerUtility: Boolean Operator V2](docs-cn/ports-15.md#node-141) | `LayerUtility: BooleanOperatorV2` | 3 / 2 | `BOOLEAN` · `STRING` |
| [LayerUtility: Choice Text Preset](docs-cn/ports-15.md#node-142) | `LayerUtility: ChoiceTextPreset` | 5 / 0 | `STRING` |
| [LayerUtility: Float](docs-cn/ports-15.md#node-143) | `LayerUtility: Float` | 1 / 0 | `FLOAT` · `STRING` |
| [LayerUtility: Gray Value](docs-cn/ports-15.md#node-144) | `LayerUtility: GrayValue` | 1 / 0 | `INT` |
| [LayerUtility: HSV Value](docs-cn/ports-15.md#node-145) | `LayerUtility: HSV Value` | 1 / 0 | `INT` |
| [LayerUtility: If](docs-cn/ports-15.md#node-146) | `LayerUtility: If `（末尾含一个空格） | 3 / 0 | `*` |
| [LayerUtility: Image Batch To List(Multi)](docs-cn/ports-15.md#node-147) | `LayerUtility: ImageBatchToList` | 2 / 0 | `IMAGE` |
| [LayerUtility: Image List To Batch(Multi)](docs-cn/ports-15.md#node-148) | `LayerUtility: ImageListToBatch` | 1 / 0 | `IMAGE` |
| [LayerUtility: Integer](docs-cn/ports-15.md#node-149) | `LayerUtility: Integer` | 1 / 0 | `INT` · `STRING` |
| [LayerUtility: Number Calculator](docs-cn/ports-15.md#node-150) | `LayerUtility: NumberCalculator` | 3 / 0 | `INT` · `FLOAT` |
| [LayerUtility: Number Calculator V2](docs-cn/ports-16.md#node-151) | `LayerUtility: NumberCalculatorV2` | 3 / 2 | `INT` · `FLOAT` · `STRING` |
| [LayerUtility: PrintInfo](docs-cn/ports-16.md#node-152) | `LayerUtility: PrintInfo` | 1 / 0 | `STRING` |
| [LayerUtility: Random Generator](docs-cn/ports-16.md#node-153) | `LayerUtility: RandomGenerator` | 4 / 1 | `INT` · `FLOAT` · `BOOLEAN` |
| [LayerUtility: Random Generator V2](docs-cn/ports-16.md#node-154) | `LayerUtility: RandomGeneratorV2` | 5 / 1 | `INT` · `FLOAT` · `BOOLEAN` |
| [LayerUtility: RGB Value](docs-cn/ports-16.md#node-155) | `LayerUtility: RGB Value` | 1 / 0 | `INT` |
| [LayerUtility: Seed](docs-cn/ports-16.md#node-156) | `LayerUtility: Seed` | 1 / 0 | `INT` |
| [LayerUtility: String](docs-cn/ports-16.md#node-157) | `LayerUtility: String` | 1 / 0 | `STRING` |
| [LayerUtility: String Condition](docs-cn/ports-16.md#node-158) | `LayerUtility: StringCondition` | 3 / 0 | `BOOLEAN` · `STRING` |
| [LayerUtility: Switch Case](docs-cn/ports-16.md#node-159) | `LayerUtility: SwitchCase` | 5 / 3 | `*` |
| [LayerUtility: Text Preseter](docs-cn/ports-16.md#node-160) | `LayerUtility: TextPreseter` | 2 / 1 | `LS_TEXT_PRESET` |
| [LayerUtility: TextBox](docs-cn/ports-17.md#node-161) | `LayerUtility: TextBox` | 1 / 0 | `STRING` |
| [LayerUtility: TextJoin](docs-cn/ports-17.md#node-162) | `LayerUtility: TextJoin` | 1 / 3 | `STRING` |
| [LayerUtility: TextJoinV2](docs-cn/ports-17.md#node-163) | `LayerUtility: TextJoinV2` | 2 / 3 | `STRING` |
| [LayerUtility: XY to Percent](docs-cn/ports-17.md#node-164) | `LayerUtility: XY to Percent` | 4 / 0 | `FLOAT` |
| [LayerUtility: Batch Selector](docs-cn/ports-17.md#node-165) | `LayerUtility: BatchSelector` | 1 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: Image Tagger Save](docs-cn/ports-17.md#node-166) | `LayerUtility: ImageTaggerSave` | 8 / 0 | 执行终点 |
| [LayerUtility: Image Tagger Save V2](docs-cn/ports-17.md#node-167) | `LayerUtility: ImageTaggerSaveV2` | 10 / 0 | 执行终点 |
| [LayerUtility: Load Images From Path](docs-cn/ports-17.md#node-168) | `LayerUtility: LoadImagesFromPath` | 1 / 2 | `IMAGE` · `MASK` · `STRING` … |
| [LayerUtility: Purge VRAM](docs-cn/ports-17.md#node-169) | `LayerUtility: PurgeVRAM` | 3 / 0 | 执行终点 |
| [LayerUtility: Purge VRAM V2](docs-cn/ports-17.md#node-170) | `LayerUtility: PurgeVRAM V2` | 3 / 0 | `*` |
| [LayerUtility: Queue Stop](docs-cn/ports-18.md#node-171) | `LayerUtility: QueueStop` | 3 / 0 | `*` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-layerstyle-offline

Offline-ready, memory-guarded repackaging of [ComfyUI_LayerStyle](https://github.com/chflame163/ComfyUI_LayerStyle) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`163` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `11` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `2` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
