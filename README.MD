# LayerStyle

简体中文 · [English](README.en.md)

## 简介

用图层和遮罩组织图像合成，并对亮度、对比度、色温和高光阴影分别调色。

**主要功能**

- 按图层设置混合模式和不透明度
- 支持独立图层遮罩和遮罩反转
- 可分别调整色温、亮度、对比度和饱和度

<details>
<summary>常用参数的可选值</summary>

- [LayerUtility: ImageBlend](docs-cn/ports-11.md#node-110) · `blend_mode`  
  `normal` · `multply` · `screen` · `add` · `subtract` · `difference` · `darker` · `lighter` · `color_burn` · `color_dodge` · `linear_burn` · `linear_dodge` · `overlay` · `soft_light` · `hard_light` · `vivid_light` · `pin_light` · `linear_light` · `hard_mix`

</details>

<a name="catalog"></a>

[查看全部 171 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>匹配前后景色调并合成</summary>

合成前先对照前景和背景的色温与亮度，再用遮罩限定叠加范围。检查发丝或半透明边缘时，可以单独调整高光和阴影。

相关节点　[LayerColor: ColorTemperature](docs-cn/ports-01.md#node-10) · [LayerColor: Brightness &amp; Contrast](docs-cn/ports-01.md#node-4) · [LayerUtility: ImageBlend](docs-cn/ports-11.md#node-110)

![匹配前后景色调并合成](docs-cn/art/workflow.svg)

![LayerColor: ColorTemperature 接线图](docs-cn/art/node-010.svg)

</details>

<details>
<summary>反转全部颜色通道</summary>

对纯色图 `#4280D4` 使用 `RGB` 模式，同时反转红、绿、蓝三个通道。

示例节点　[LayerColor: Negative](docs-cn/ports-02.md#node-17)

![反转全部颜色通道](docs-cn/art/node-017.svg)

</details>

<details>
<summary>用渐变蒙版融合两张照片</summary>

![用渐变蒙版融合两张照片](image/create_gradient_mask_example.jpg)

</details>

<details>
<summary>为产品图添加投影</summary>

![为产品图添加投影](image/drop_shadow_example.jpg)

</details>

## ComfyUI 工作流

[反转全部颜色通道 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/058-layer-negative.json)

预览图尺寸应为 `64 × 64` 像素。

[用渐变蒙版融合两张照片 · JSON](workflow/create_gradient_mask_example.json) · [为产品图添加投影 · JSON](workflow/drop_shadow_example.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-layerstyle-offline@2.0.47 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `LayerUtility: ImageBlend`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
