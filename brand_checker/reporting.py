import json
from typing import List
from pathlib import Path
from .schemas import Guideline, ImageCheckResults, Summary
from .logger import logger
import  os
from dataclasses import asdict


def write_json_report(data: List[ImageCheckResults], path: str | Path):
    logger.info(f"Creating summary in this path: {path}")
    p = Path(path)
    p.parent.mkdir(parents= True, exist_ok= True) # create the parents directories if don't exist, and not raise an error if the path exists
        
    with p.open("w", encoding= "utf-8") as f:
        json.dump([asdict(d) for d in data], f, indent = 2, ensure_ascii= False)

def summarize(data: List[ImageCheckResults]) -> Summary:
    total = len(data)
    passed = sum(1 for d in data if d.passed_all)
    return Summary(total, passed, ((100*passed)/total if total else 0.0))