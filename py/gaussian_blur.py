
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_58c0bff982'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import torch
from .imagefunc import log, tensor2pil, pil2tensor, gaussian_blur



class GaussianBlur:

    def __init__(self):
        self.NODE_NAME = 'GaussianBlur'

    @classmethod
    def INPUT_TYPES(self):

        return {
            "required": {
                "image": ("IMAGE", ),  #
                "blur": ("INT", {"default": 20, "min": 1, "max": 999, "step": 1}),  # 模糊
            },
            "optional": {
            }
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)
    FUNCTION = 'gaussian_blur'
    CATEGORY = '😺dzNodes/LayerFilter'

    def gaussian_blur(self, image, blur):

        ret_images = []

        for i in image:
            _canvas = tensor2pil(torch.unsqueeze(i, 0)).convert('RGB')

            ret_images.append(pil2tensor(gaussian_blur(_canvas, blur)))

        log(f"{self.NODE_NAME} Processed {len(ret_images)} image(s).", message_type='finish')
        return (_om.guarded_cat(ret_images, dim=0),)


class LS_GaussianBlurV2:

    def __init__(self):
        self.NODE_NAME = 'GaussianBlurV2'

    @classmethod
    def INPUT_TYPES(self):

        return {
            "required": {
                "image": ("IMAGE", ),  #
                "blur": ("FLOAT", {"default": 20, "min": 0, "max": 1000, "step": 0.05}),  # 模糊
            },
            "optional": {
            }
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)
    FUNCTION = 'gaussian_blur_v2'
    CATEGORY = '😺dzNodes/LayerFilter'

    def gaussian_blur_v2(self, image, blur):

        ret_images = []

        if blur:
            for i in image:
                _canvas = tensor2pil(torch.unsqueeze(i, 0)).convert('RGB')

                ret_images.append(pil2tensor(gaussian_blur(_canvas, blur)))
        else:
            return (image,)

        log(f"{self.NODE_NAME} Processed {len(ret_images)} image(s).", message_type='finish')
        return (_om.guarded_cat(ret_images, dim=0),)

NODE_CLASS_MAPPINGS = {
    "LayerFilter: GaussianBlur": GaussianBlur,
    "LayerFilter: GaussianBlurV2": LS_GaussianBlurV2
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "LayerFilter: GaussianBlur": "LayerFilter: GaussianBlur",
    "LayerFilter: GaussianBlurV2": "LayerFilter: Gaussian Blur V2"
}