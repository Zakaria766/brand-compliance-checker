from .model import VisionLanguageModel
from pathlib import Path
from typing import List, Dict, Any
from .schemas import Guideline, ImageCheckResults, ModelOutputWithGuideline, ModelOutput
from .image_loader import load_image
from .exceptions import InferenceError
import time
from .logger import logger

def check_single_image(
        model: VisionLanguageModel,
        image_path: Path,
        guidelines: List[Guideline],
    )-> ImageCheckResults:
    logger.info(f"Checking this image {image_path}")
    img = load_image(image_path)
    results: List[ModelOutputWithGuideline] =[]
    start = time.time()
    passed_guidelines: float = 0
    for gl in guidelines:
        logger.info(f"\t Checking this Guideline : {gl.text}")
        try:
            raw: ModelOutput = model.infer_yes_no(img, gl.text)
            model_output_with_guideline = ModelOutputWithGuideline(raw_answer= raw.raw_answer, passed= raw.passed, reason= raw.reason, guideline= gl)
            logger.info(f"\t Success:  : {model_output_with_guideline}")
            results.append(model_output_with_guideline)
            if raw.passed:
                passed_guidelines += 1
        except InferenceError as e:
            model_output_with_guideline = ModelOutputWithGuideline(raw_answer= "", passed= False, reason= f"InfereneceError: {e}", guideline= gl)
            logger.info(f"\t Success:  : {model_output_with_guideline}")
            results.append(
                model_output_with_guideline
            )

    elapsed_ms = int((time.time() - start)*1000)
    passed_all = all(model_output_with_guideline.passed for model_output_with_guideline in results)
    
    image_results = ImageCheckResults(
        image= str(image_path),
        results= results,
        passed_all= passed_all,
        passed_perc= passed_guidelines/len(guidelines),
        elapsed_ms = elapsed_ms
    )
    logger.info(f"Image {str(image_path)} respects {image_results.passed_perc} of {len(guidelines)} guidelines")
    return image_results
            
def batch_check(
    model: VisionLanguageModel,
    image_paths: List[Path],
    guidelines: List[Guideline],
    fail_fast: bool = False,
) -> List[ImageCheckResults]:
    
    results: List[ImageCheckResults] = []
    for p in image_paths:
        record = check_single_image(model, p, guidelines)
        results.append(record)
        if fail_fast and not record.passed_all:
            break
    
    return results
    