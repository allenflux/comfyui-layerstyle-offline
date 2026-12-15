# LayerStyle · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [😺dzNodes/LayerColor](#group-1) (21)
- [😺dzNodes/LayerFilter](#group-2) (16)
- [😺dzNodes/LayerMask](#group-3) (31)
- [😺dzNodes/LayerStyle](#group-4) (16)
- [😺dzNodes/LayerUtility](#group-5) (53)
- [😺dzNodes/LayerUtility/Data](#group-6) (27)
- [😺dzNodes/LayerUtility/SystemIO](#group-7) (7)

</details>

<a name="group-1"></a>

### 😺dzNodes/LayerColor

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerColor: AutoAdjust](ports-01.md#node-1) | `LayerColor: AutoAdjust` | 8 / 0 | `IMAGE` |
| [LayerColor: AutoAdjust V2](ports-01.md#node-2) | `LayerColor: AutoAdjustV2` | 9 / 1 | `IMAGE` |
| [LayerColor: AutoBrightness](ports-01.md#node-3) | `LayerColor: AutoBrightness` | 3 / 1 | `IMAGE` |
| [LayerColor: Brightness &amp; Contrast](ports-01.md#node-4) | `LayerColor: Brightness & Contrast` | 4 / 0 | `IMAGE` |
| [LayerColor: Brightness Contrast V2](ports-01.md#node-5) | `LayerColor: BrightnessContrastV2` | 4 / 0 | `IMAGE` |
| [LayerColor: Color of Shadow &amp; Highlight](ports-01.md#node-6) | `LayerColor: Color of Shadow & Highlight` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorAdapter](ports-01.md#node-7) | `LayerColor: ColorAdapter` | 3 / 0 | `IMAGE` |
| [LayerColor: ColorBalance](ports-01.md#node-8) | `LayerColor: ColorBalance` | 4 / 0 | `IMAGE` |
| [LayerColor: Colorof Shadow Highlight V2](ports-01.md#node-9) | `LayerColor: ColorofShadowHighlightV2` | 11 / 1 | `IMAGE` |
| [LayerColor: ColorTemperature](ports-01.md#node-10) | `LayerColor: ColorTemperature` | 2 / 0 | `IMAGE` |
| [LayerColor: Exposure](ports-02.md#node-11) | `LayerColor: Exposure` | 2 / 0 | `IMAGE` |
| [LayerColor: Gamma](ports-02.md#node-12) | `LayerColor: Gamma` | 2 / 0 | `IMAGE` |
| [LayerColor: HSV](ports-02.md#node-13) | `LayerColor: HSV` | 4 / 0 | `IMAGE` |
| [LayerColor: LAB](ports-02.md#node-14) | `LayerColor: LAB` | 4 / 0 | `IMAGE` |
| [LayerColor: Levels](ports-02.md#node-15) | `LayerColor: Levels` | 7 / 0 | `IMAGE` |
| [LayerColor: LUT Apply](ports-02.md#node-16) | `LayerColor: LUT Apply` | 4 / 0 | `IMAGE` |
| [LayerColor: Negative](ports-02.md#node-17) | `LayerColor: Negative` | 2 / 0 | `IMAGE` |
| [LayerColor: RGB](ports-02.md#node-18) | `LayerColor: RGB` | 4 / 0 | `IMAGE` |
| [LayerColor: YUV](ports-02.md#node-19) | `LayerColor: YUV` | 4 / 0 | `IMAGE` |
| [LayerUtility: Color Name](ports-02.md#node-20) | `LayerUtility: ColorName` | 2 / 0 | `STRING` |
| [LayerUtility: Name To Color](ports-03.md#node-21) | `LayerUtility: NameToColor` | 7 / 1 | `IMAGE` · `STRING` |

<a name="group-2"></a>

### 😺dzNodes/LayerFilter

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerFilter: Add Grain](ports-03.md#node-22) | `LayerFilter: AddGrain` | 4 / 0 | `IMAGE` |
| [LayerFilter: ChannelShake](ports-03.md#node-23) | `LayerFilter: ChannelShake` | 4 / 0 | `IMAGE` |
| [LayerFilter: ColorMap](ports-03.md#node-24) | `LayerFilter: ColorMap` | 3 / 0 | `IMAGE` |
| [LayerFilter: Distort Displace](ports-03.md#node-25) | `LayerFilter: DistortDisplace` | 9 / 1 | `IMAGE` |
| [LayerFilter: Film](ports-03.md#node-26) | `LayerFilter: Film` | 13 / 1 | `IMAGE` |
| [LayerFilter: Film V2](ports-03.md#node-27) | `LayerFilter: FilmV2` | 14 / 1 | `IMAGE` |
| [LayerFilter: Gaussian Blur V2](ports-03.md#node-28) | `LayerFilter: GaussianBlurV2` | 2 / 0 | `IMAGE` |
| [LayerFilter: GaussianBlur](ports-03.md#node-29) | `LayerFilter: GaussianBlur` | 2 / 0 | `IMAGE` |
| [LayerFilter: HalfTone](ports-03.md#node-30) | `LayerFilter: HalfTone` | 7 / 1 | `IMAGE` |
| [LayerFilter: HDR Effects](ports-04.md#node-31) | `LayerFilter: HDREffects` | 7 / 0 | `IMAGE` |
| [LayerFilter: LightLeak](ports-04.md#node-32) | `LayerFilter: LightLeak` | 6 / 0 | `IMAGE` |
| [LayerFilter: MotionBlur](ports-04.md#node-33) | `LayerFilter: MotionBlur` | 3 / 0 | `IMAGE` |
| [LayerFilter: Sharp &amp; Soft](ports-04.md#node-34) | `LayerFilter: Sharp & Soft` | 2 / 0 | `IMAGE` |
| [LayerFilter: SkinBeauty](ports-04.md#node-35) | `LayerFilter: SkinBeauty` | 4 / 0 | `IMAGE` · `MASK` |
| [LayerFilter: SoftLight](ports-04.md#node-36) | `LayerFilter: SoftLight` | 4 / 0 | `IMAGE` |
| [LayerFilter: WaterColor](ports-04.md#node-37) | `LayerFilter: WaterColor` | 3 / 0 | `IMAGE` |

<a name="group-3"></a>

### 😺dzNodes/LayerMask

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerMask: BlendIf Mask](ports-04.md#node-38) | `LayerMask: BlendIf Mask` | 7 / 1 | `MASK` |
| [LayerMask: CreateGradientMask](ports-04.md#node-39) | `LayerMask: CreateGradientMask` | 6 / 1 | `MASK` |
| [LayerMask: DrawRoundedRectangle](ports-04.md#node-40) | `LayerMask: DrawRoundedRectangle` | 4 / 1 | `MASK` |
| [LayerMask: Image To Mask](ports-05.md#node-41) | `LayerMask: ImageToMask` | 6 / 1 | `MASK` |
| [LayerMask: Load Segformer Model](ports-05.md#node-42) | `LayerMask: LoadSegformerModel` | 2 / 0 | `LS_SEGFORMER_MODEL` |
| [LayerMask: Mask Box Detect](ports-05.md#node-43) | `LayerMask: MaskBoxDetect` | 5 / 0 | `IMAGE` · `FLOAT` · `INT` … |
| [LayerMask: Mask Box Extend](ports-05.md#node-44) | `LayerMask: MaskBoxExtend` | 6 / 0 | `MASK` · `FLOAT` · `INT` … |
| [LayerMask: Mask by Color](ports-05.md#node-45) | `LayerMask: MaskByColor` | 7 / 1 | `MASK` |
| [LayerMask: Mask Grain](ports-05.md#node-46) | `LayerMask: MaskGrain` | 3 / 0 | `MASK` |
| [LayerMask: MaskEdgeShrink](ports-05.md#node-47) | `LayerMask: MaskEdgeShrink` | 6 / 0 | `MASK` |
| [LayerMask: MaskEdgeUltraDetail](ports-05.md#node-48) | `LayerMask: MaskEdgeUltraDetail` | 9 / 0 | `IMAGE` · `MASK` |
| [LayerMask: MaskEdgeUltraDetail V2](ports-05.md#node-49) | `LayerMask: MaskEdgeUltraDetail V2` | 12 / 0 | `IMAGE` · `MASK` |
| [LayerMask: MaskEdgeUltraDetail V3](ports-05.md#node-50) | `LayerMask: MaskEdgeUltraDetail V3` | 16 / 1 | `IMAGE` · `MASK` |
| [LayerMask: MaskGradient](ports-06.md#node-51) | `LayerMask: MaskGradient` | 6 / 0 | `MASK` |
| [LayerMask: MaskGrow](ports-06.md#node-52) | `LayerMask: MaskGrow` | 4 / 0 | `MASK` |
| [LayerMask: MaskInvert](ports-06.md#node-53) | `LayerMask: MaskInvert` | 1 / 0 | `MASK` |
| [LayerMask: MaskMotionBlur](ports-06.md#node-54) | `LayerMask: MaskMotionBlur` | 4 / 0 | `MASK` |
| [LayerMask: MaskPreview](ports-06.md#node-55) | `LayerMask: MaskPreview` | 1 / 0 | `IMAGE` |
| [LayerMask: MaskStroke](ports-06.md#node-56) | `LayerMask: MaskStroke` | 5 / 0 | `MASK` |
| [LayerMask: PixelSpread](ports-06.md#node-57) | `LayerMask: PixelSpread` | 3 / 1 | `IMAGE` |
| [LayerMask: RemBgUltra](ports-06.md#node-58) | `LayerMask: RemBgUltra` | 5 / 0 | `IMAGE` · `MASK` |
| [LayerMask: RmBgUltra V2](ports-06.md#node-59) | `LayerMask: RmBgUltra V2` | 9 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Segformer B2 Clothes Ultra](ports-06.md#node-60) | `LayerMask: SegformerB2ClothesUltra` | 25 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Segformer Clothes Pipeline](ports-07.md#node-61) | `LayerMask: SegformerClothesPipelineLoader` | 18 / 0 | `SegPipeline` |
| [LayerMask: Segformer Clothes Setting](ports-07.md#node-62) | `LayerMask: SegformerClothesSetting` | 17 / 0 | `LS_SEGFORMER_SETTING` |
| [LayerMask: Segformer Fashion Pipeline](ports-07.md#node-63) | `LayerMask: SegformerFashionPipelineLoader` | 47 / 0 | `SegPipeline` |
| [LayerMask: Segformer Fashion Setting](ports-07.md#node-64) | `LayerMask: SegformerFashionSetting` | 46 / 0 | `LS_SEGFORMER_SETTING` |
| [LayerMask: Segformer Ultra V2](ports-07.md#node-65) | `LayerMask: SegformerUltraV2` | 10 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Segformer Ultra V3](ports-07.md#node-66) | `LayerMask: SegformerUltraV3` | 10 / 0 | `IMAGE` · `MASK` |
| [LayerMask: Shadow &amp; Highlight Mask](ports-07.md#node-67) | `LayerMask: Shadow & Highlight Mask` | 5 / 1 | `MASK` |
| [LayerMask: Shadow Highlight Mask V2](ports-07.md#node-68) | `LayerMask: ShadowHighlightMaskV2` | 5 / 1 | `MASK` |

<a name="group-4"></a>

### 😺dzNodes/LayerStyle

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerStyle: ColorOverlay](ports-07.md#node-69) | `LayerStyle: ColorOverlay` | 6 / 1 | `IMAGE` |
| [LayerStyle: ColorOverlay V2](ports-07.md#node-70) | `LayerStyle: ColorOverlay V2` | 6 / 1 | `IMAGE` |
| [LayerStyle: DropShadow](ports-08.md#node-71) | `LayerStyle: DropShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V2](ports-08.md#node-72) | `LayerStyle: DropShadow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: DropShadow V3](ports-08.md#node-73) | `LayerStyle: DropShadow V3` | 9 / 2 | `IMAGE` |
| [LayerStyle: Gradient Map](ports-08.md#node-74) | `LayerStyle: Gradient Map` | 6 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay](ports-08.md#node-75) | `LayerStyle: GradientOverlay` | 10 / 1 | `IMAGE` |
| [LayerStyle: GradientOverlay V2](ports-08.md#node-76) | `LayerStyle: GradientOverlay V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow](ports-08.md#node-77) | `LayerStyle: InnerGlow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerGlow V2](ports-08.md#node-78) | `LayerStyle: InnerGlow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow](ports-08.md#node-79) | `LayerStyle: InnerShadow` | 10 / 1 | `IMAGE` |
| [LayerStyle: InnerShadow V2](ports-08.md#node-80) | `LayerStyle: InnerShadow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: OuterGlow](ports-09.md#node-81) | `LayerStyle: OuterGlow` | 10 / 1 | `IMAGE` |
| [LayerStyle: OuterGlow V2](ports-09.md#node-82) | `LayerStyle: OuterGlow V2` | 10 / 1 | `IMAGE` |
| [LayerStyle: Stroke](ports-09.md#node-83) | `LayerStyle: Stroke` | 9 / 1 | `IMAGE` |
| [LayerStyle: Stroke V2](ports-09.md#node-84) | `LayerStyle: Stroke V2` | 9 / 1 | `IMAGE` |

<a name="group-5"></a>

### 😺dzNodes/LayerUtility

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: Check Mask](ports-09.md#node-85) | `LayerUtility: CheckMask` | 3 / 0 | `BOOLEAN` |
| [LayerUtility: Check Mask V2](ports-09.md#node-86) | `LayerUtility: CheckMaskV2` | 4 / 0 | `BOOLEAN` |
| [LayerUtility: ColorImage](ports-09.md#node-87) | `LayerUtility: ColorImage` | 3 / 0 | `IMAGE` |
| [LayerUtility: ColorImage V2](ports-09.md#node-88) | `LayerUtility: ColorImage V2` | 4 / 1 | `IMAGE` |
| [LayerUtility: ColorPicker](ports-09.md#node-89) | `LayerUtility: ColorPicker` | 2 / 0 | `STRING` |
| [LayerUtility: CropBoxResolve](ports-09.md#node-90) | `LayerUtility: CropBoxResolve` | 1 / 0 | `INT` |
| [LayerUtility: CropByMask](ports-10.md#node-91) | `LayerUtility: CropByMask` | 8 / 0 | `IMAGE` · `MASK` · `BOX` |
| [LayerUtility: CropByMask V2](ports-10.md#node-92) | `LayerUtility: CropByMask V2` | 9 / 1 | `IMAGE` · `MASK` · `BOX` |
| [LayerUtility: CropByMask V3](ports-10.md#node-93) | `LayerUtility: CropByMask V3` | 9 / 1 | `IMAGE` · `MASK` · `BOX` |
| [LayerUtility: ExtendCanvas](ports-10.md#node-94) | `LayerUtility: ExtendCanvas` | 7 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ExtendCanvas V2](ports-10.md#node-95) | `LayerUtility: ExtendCanvasV2` | 7 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: Flux Kontext Image Scale](ports-10.md#node-96) | `LayerUtility: FluxKontextImageScale` | 2 / 0 | `IMAGE` |
| [LayerUtility: Get Main Colors](ports-10.md#node-97) | `LayerUtility: GetMainColors` | 2 / 0 | `IMAGE` · `STRING` |
| [LayerUtility: Get Main Colors V2](ports-10.md#node-98) | `LayerUtility: GetMainColorsV2` | 2 / 0 | `IMAGE` · `STRING` |
| [LayerUtility: GetImageSize](ports-10.md#node-99) | `LayerUtility: GetImageSize` | 1 / 0 | `INT` · `BOX` |
| [LayerUtility: GradientImage](ports-10.md#node-100) | `LayerUtility: GradientImage` | 5 / 0 | `IMAGE` |
| [LayerUtility: GradientImage V2](ports-11.md#node-101) | `LayerUtility: GradientImage V2` | 6 / 1 | `IMAGE` |
| [LayerUtility: H/L Frequency Detail Restore](ports-11.md#node-102) | `LayerUtility: HLFrequencyDetailRestore` | 5 / 1 | `IMAGE` |
| [LayerUtility: IC Mask](ports-11.md#node-103) | `LayerUtility: ICMask` | 4 / 3 | `IMAGE` · `MASK` · `ICMASK_DATA` |
| [LayerUtility: IC Mask Crop Back](ports-11.md#node-104) | `LayerUtility: ICMaskCropBack` | 2 / 0 | `IMAGE` |
| [LayerUtility: Image Composite Handle Mask](ports-11.md#node-105) | `LayerUtility: ImageCompositeHandleMask` | 21 / 1 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: Image Mask Scale As](ports-11.md#node-106) | `LayerUtility: ImageMaskScaleAs` | 3 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: Image Mask Scale As V2](ports-11.md#node-107) | `LayerUtility: ImageMaskScaleAsV2` | 4 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: Image Reel](ports-11.md#node-108) | `LayerUtility: ImageReel` | 7 / 3 | `Reel` |
| [LayerUtility: Image Reel Composit](ports-11.md#node-109) | `LayerUtility: ImageReelComposit` | 5 / 3 | `IMAGE` |
| [LayerUtility: ImageBlend](ports-11.md#node-110) | `LayerUtility: ImageBlend` | 5 / 1 | `IMAGE` |
| [LayerUtility: ImageBlend V2](ports-12.md#node-111) | `LayerUtility: ImageBlend V2` | 5 / 1 | `IMAGE` |
| [LayerUtility: ImageBlendAdvance](ports-12.md#node-112) | `LayerUtility: ImageBlendAdvance` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageBlendAdvance V2](ports-12.md#node-113) | `LayerUtility: ImageBlendAdvance V2` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageBlendAdvance V3](ports-12.md#node-114) | `LayerUtility: ImageBlendAdvance V3` | 12 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: ImageChannelMerge](ports-12.md#node-115) | `LayerUtility: ImageChannelMerge` | 4 / 1 | `IMAGE` |
| [LayerUtility: ImageChannelSplit](ports-12.md#node-116) | `LayerUtility: ImageChannelSplit` | 2 / 0 | `IMAGE` |
| [LayerUtility: ImageCombineAlpha](ports-12.md#node-117) | `LayerUtility: ImageCombineAlpha` | 2 / 0 | `IMAGE` |
| [LayerUtility: ImageHub](ports-12.md#node-118) | `LayerUtility: ImageHub` | 2 / 18 | `IMAGE` · `MASK` |
| [LayerUtility: ImageOpacity](ports-12.md#node-119) | `LayerUtility: ImageOpacity` | 3 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: ImageRemoveAlpha](ports-12.md#node-120) | `LayerUtility: ImageRemoveAlpha` | 3 / 1 | `IMAGE` |
| [LayerUtility: ImageScaleByAspectRatio](ports-13.md#node-121) | `LayerUtility: ImageScaleByAspectRatio` | 8 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageScaleByAspectRatio V2](ports-13.md#node-122) | `LayerUtility: ImageScaleByAspectRatio V2` | 9 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageScaleRestore](ports-13.md#node-123) | `LayerUtility: ImageScaleRestore` | 5 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageScaleRestore V2](ports-13.md#node-124) | `LayerUtility: ImageScaleRestore V2` | 5 / 2 | `IMAGE` · `MASK` · `BOX` … |
| [LayerUtility: ImageShift](ports-13.md#node-125) | `LayerUtility: ImageShift` | 7 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: LayerImageTransform](ports-13.md#node-126) | `LayerUtility: LayerImageTransform` | 9 / 0 | `IMAGE` |
| [LayerUtility: LayerMaskTransform](ports-13.md#node-127) | `LayerUtility: LayerMaskTransform` | 9 / 0 | `MASK` |
| [LayerUtility: Load VQA Model](ports-13.md#node-128) | `LayerUtility: LoadVQAModel` | 3 / 0 | `VQA_MODEL` |
| [LayerUtility: Nano Banana Image Scale](ports-13.md#node-129) | `LayerUtility: NanoBananaImageScale` | 2 / 0 | `IMAGE` |
| [LayerUtility: Pad Image Batch to 8n+1](ports-13.md#node-130) | `LayerUtility: Pad Image Batch to 8n+1` | 3 / 0 | `IMAGE` · `INT` |
| [LayerUtility: Restore Pad Image Batch](ports-14.md#node-131) | `LayerUtility: Restore Pad Image Batch` | 2 / 0 | `IMAGE` |
| [LayerUtility: RestoreCropBox](ports-14.md#node-132) | `LayerUtility: RestoreCropBox` | 4 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: RoundedRectangle](ports-14.md#node-133) | `LayerUtility: RoundedRectangle` | 12 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: SimpleTextImage](ports-14.md#node-134) | `LayerUtility: SimpleTextImage` | 13 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: TextImage](ports-14.md#node-135) | `LayerUtility: TextImage` | 14 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: TextImage V2](ports-14.md#node-136) | `LayerUtility: TextImage V2` | 14 / 1 | `IMAGE` · `MASK` |
| [LayerUtility: VQA Prompt](ports-14.md#node-137) | `LayerUtility: VQAPrompt` | 3 / 0 | `STRING` |

<a name="group-6"></a>

### 😺dzNodes/LayerUtility/Data

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: Any Rerouter](ports-14.md#node-138) | `LayerUtility: AnyRerouter` | 1 / 0 | `*` |
| [LayerUtility: Boolean](ports-14.md#node-139) | `LayerUtility: Boolean` | 1 / 0 | `BOOLEAN` · `STRING` |
| [LayerUtility: Boolean Operator](ports-14.md#node-140) | `LayerUtility: BooleanOperator` | 3 / 0 | `BOOLEAN` |
| [LayerUtility: Boolean Operator V2](ports-15.md#node-141) | `LayerUtility: BooleanOperatorV2` | 3 / 2 | `BOOLEAN` · `STRING` |
| [LayerUtility: Choice Text Preset](ports-15.md#node-142) | `LayerUtility: ChoiceTextPreset` | 5 / 0 | `STRING` |
| [LayerUtility: Float](ports-15.md#node-143) | `LayerUtility: Float` | 1 / 0 | `FLOAT` · `STRING` |
| [LayerUtility: Gray Value](ports-15.md#node-144) | `LayerUtility: GrayValue` | 1 / 0 | `INT` |
| [LayerUtility: HSV Value](ports-15.md#node-145) | `LayerUtility: HSV Value` | 1 / 0 | `INT` |
| [LayerUtility: If](ports-15.md#node-146) | `LayerUtility: If ` (includes one trailing space) | 3 / 0 | `*` |
| [LayerUtility: Image Batch To List(Multi)](ports-15.md#node-147) | `LayerUtility: ImageBatchToList` | 2 / 0 | `IMAGE` |
| [LayerUtility: Image List To Batch(Multi)](ports-15.md#node-148) | `LayerUtility: ImageListToBatch` | 1 / 0 | `IMAGE` |
| [LayerUtility: Integer](ports-15.md#node-149) | `LayerUtility: Integer` | 1 / 0 | `INT` · `STRING` |
| [LayerUtility: Number Calculator](ports-15.md#node-150) | `LayerUtility: NumberCalculator` | 3 / 0 | `INT` · `FLOAT` |
| [LayerUtility: Number Calculator V2](ports-16.md#node-151) | `LayerUtility: NumberCalculatorV2` | 3 / 2 | `INT` · `FLOAT` · `STRING` |
| [LayerUtility: PrintInfo](ports-16.md#node-152) | `LayerUtility: PrintInfo` | 1 / 0 | `STRING` |
| [LayerUtility: Random Generator](ports-16.md#node-153) | `LayerUtility: RandomGenerator` | 4 / 1 | `INT` · `FLOAT` · `BOOLEAN` |
| [LayerUtility: Random Generator V2](ports-16.md#node-154) | `LayerUtility: RandomGeneratorV2` | 5 / 1 | `INT` · `FLOAT` · `BOOLEAN` |
| [LayerUtility: RGB Value](ports-16.md#node-155) | `LayerUtility: RGB Value` | 1 / 0 | `INT` |
| [LayerUtility: Seed](ports-16.md#node-156) | `LayerUtility: Seed` | 1 / 0 | `INT` |
| [LayerUtility: String](ports-16.md#node-157) | `LayerUtility: String` | 1 / 0 | `STRING` |
| [LayerUtility: String Condition](ports-16.md#node-158) | `LayerUtility: StringCondition` | 3 / 0 | `BOOLEAN` · `STRING` |
| [LayerUtility: Switch Case](ports-16.md#node-159) | `LayerUtility: SwitchCase` | 5 / 3 | `*` |
| [LayerUtility: Text Preseter](ports-16.md#node-160) | `LayerUtility: TextPreseter` | 2 / 1 | `LS_TEXT_PRESET` |
| [LayerUtility: TextBox](ports-17.md#node-161) | `LayerUtility: TextBox` | 1 / 0 | `STRING` |
| [LayerUtility: TextJoin](ports-17.md#node-162) | `LayerUtility: TextJoin` | 1 / 3 | `STRING` |
| [LayerUtility: TextJoinV2](ports-17.md#node-163) | `LayerUtility: TextJoinV2` | 2 / 3 | `STRING` |
| [LayerUtility: XY to Percent](ports-17.md#node-164) | `LayerUtility: XY to Percent` | 4 / 0 | `FLOAT` |

<a name="group-7"></a>

### 😺dzNodes/LayerUtility/SystemIO

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerUtility: Batch Selector](ports-17.md#node-165) | `LayerUtility: BatchSelector` | 1 / 2 | `IMAGE` · `MASK` |
| [LayerUtility: Image Tagger Save](ports-17.md#node-166) | `LayerUtility: ImageTaggerSave` | 8 / 0 | Output node |
| [LayerUtility: Image Tagger Save V2](ports-17.md#node-167) | `LayerUtility: ImageTaggerSaveV2` | 10 / 0 | Output node |
| [LayerUtility: Load Images From Path](ports-17.md#node-168) | `LayerUtility: LoadImagesFromPath` | 1 / 2 | `IMAGE` · `MASK` · `STRING` … |
| [LayerUtility: Purge VRAM](ports-17.md#node-169) | `LayerUtility: PurgeVRAM` | 3 / 0 | Output node |
| [LayerUtility: Purge VRAM V2](ports-17.md#node-170) | `LayerUtility: PurgeVRAM V2` | 3 / 0 | `*` |
| [LayerUtility: Queue Stop](ports-18.md#node-171) | `LayerUtility: QueueStop` | 3 / 0 | `*` |
