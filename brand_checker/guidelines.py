from typing import List
from .config import Settings
from .schemas import Guideline


def default_guidelines() -> List[Guideline]:
    return [Guideline(text= guideline_text) for guideline_text in Settings.GUIDELINES]