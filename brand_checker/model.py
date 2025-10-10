import torch
from transformers import AutoProcessor, Qwen2VLForConditionalGeneration
from typing import Any, Dict
from PIL import Image
from .exceptions import ModelLoadError, InferenceError
from .config import Settings
from .schemas import ModelOutput

class VisionLanguageModel:
    """
    Wrapper around Qwen2-VL (or any other future compatible model)
    """
    
    def __init__(self, settings: Settings):
        self.settings = settings
        self._processor = None
        self._model = None
    
    def load(self):
        try:
            self._processor = AutoProcessor.from_pretrained(self.settings.model_id)
            if self.settings.device:
                device = self.settings.device
            else:
                device = "cuda" if torch.cuda.is_available() else "cpu"
            dtype = torch.float16 if device == "cuda" else torch.float32 # CUda can use half the bytes to speed computation
            
            if device == "cuda":
                self._model = Qwen2VLForConditionalGeneration.from_pretrained(
                    self.settings.model_id,
                    device_map= "auto",# more intelligent than model.to(device)
                    torch_dtype = dtype
                )
            else:
                self._model = Qwen2VLForConditionalGeneration.from_pretrained(
                    self.settings.model_id
                )
                self._model.to(device)
            
            self._model.eval()
        except Exception as e:
            raise ModelLoadError(f"Failed to load model {self.settings.model_id}: {e}")
    
    @property
    def is_loaded(self) -> bool:
        return self._model is not None and self._processor is not None
    
    def infer_yes_no(self, image: Image.Image, guideline: str) -> ModelOutput:
        if not self.is_loaded:
            raise InferenceError("Model not loader. Call load() first.")
        
        messages = [
            {"role": "system", "content": Settings.SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {"type": "image", "image": image},
                    {"type": "text", "text": f"Guideline: {guideline}\nAnswer strictly 'Yes - ...' or 'No - ...'."}
                ],
            },
        ]
        
        # 1) Build the chat prompt as text (strinng)
        chat_text = self._processor.apply_chat_template( #type: ignore
            messages,
            add_generation_prompt=True,
            tokenize=False,          # <-- IMPORTANT: return a string, not tokens
        )
        
        inputs = self._processor( # type: ignore
            text = [chat_text],
            images = [image],
            return_tensors="pt"
        ).to(self._model.device)
        
        gen_kwargs = dict(do_sample = self.settings.temperature > 0.0,
            temperature = (self.settings.temperature if self.settings.temperature > 0.0 else 1.0),
            max_new_tokens = self.settings.max_new_tokens,
            pad_token_id = getattr(self._processor.tokenizer, "eos_token_id", None),
        )
        
        try:
            with torch.inference_mode():
                generated_ids = self._model.generate(**inputs, **gen_kwargs)
        except Exception as e:
            raise InferenceError(f"Generation failed: {e}")
        
        new_tokens = generated_ids[:, inputs["input_ids"].shape[1]:]
        text: str = self._processor.batch_decode(
            new_tokens, skip_special_tokens=True, clean_up_tokenization_spaces=True
            )[0].strip()
        
        lowered = text.lower()
        passed = lowered.startswith("yes")
        reason = text.split("-", 1)[1].strip() if "-" in text else text
        
        return ModelOutput(raw_answer= text, passed= bool(passed), reason= reason)


        
        
        
        
        
            
        

    
    