from dataclasses import dataclass
import os
from typing import Optional



DEFAULT_MODEL_ID = "Qwen/Qwen2-VL-2B-Instruct"

@dataclass
class Settings:
    
    ##########################################################################################################################
    ################################# Model params ###########################################################################
    model_id: str = DEFAULT_MODEL_ID
    device: Optional[str] = None # "cuda", "cpu" or None to autto choose
    max_new_tokens: int = 64 # number of new tokens the model is allowed to generate after the input prompt
    temperature: float = 0.0 # how random the model is: close to 0 -> deterministic/focused | >1 : more diverse and messy
    SYSTEM_PROMPT = (
        "You are a brand-compliance checker for marketing visuals. "
        "Given ONE image and ONE guideline, answer strictly with:\n"
        "  'Yes - <brief reason>'  if the image satisfies the guideline, or\n"
        "  'No - <brief reason>'   if it does not.\n"
        "Be concise."
    )
    
    ############################ Images Params #################################################################################
    SUPPORTED_EXT = {".jpg", ".jpeg", ".png", ".webp"}
    
    ############################ GuideLines ####################################################################################
    GUIDELINES = [
        "The Nike swoosh logo is present and not cropped.",
        "No competitor logos are visible.",
        "Text does not cover the main product.",
        "The overall contrast is strong and the ad is not washed out.",
        "No offensive or inappropriate content is present."
    ]
    
    ############################# Run params ####################################################################################
    timeout_s: int = 120
    
    #TODO add the possibility to read from a .env file
    
    
    
    