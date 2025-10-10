from dataclasses import dataclass


@dataclass
class Guideline:
    """
    Represent a textual guideline the model should evaluate.
    """
    text: str


@dataclass
class ModelOutput:
    """
    The answer of the model: raw response, pass or not and the reason why
    """
    raw_answer: str
    passed: bool
    reason: str

@dataclass
class ModelOutputWithGuideline(ModelOutput):
    """
    ModelOutput with an associated guideline.
    """
    guideline: Guideline

@dataclass
class ImageCheckResults:
    """
    Results of checks of an image against several guidelines
    """
    image: str
    results: list[ModelOutputWithGuideline]
    passed_all: bool
    passed_perc: float # The percentage of passed guidelines
    elapsed_ms: int

@dataclass
class Summary:
    total_image: int
    passed_all: int
    pass_rate: float