import argparse
import sys
from .config import Settings
from .model import VisionLanguageModel
from .guidelines import default_guidelines
from .image_loader import collect_images
from .brand_checker import batch_check
from .reporting import write_json_report, summarize
from .logger import logger
from dataclasses import asdict

def build_parser():
    p = argparse.ArgumentParser("brand-guideline-checker",
                                description= "Run visual brand guideline compliance checks.")
    sub = p.add_subparsers(dest= "command")
    
    run = sub.add_parser("run", help= " Run checks on a directory of images")
    run.add_argument("--images-dir", required= True, help= "Directory containing images")
    run.add_argument("--output", default= "report.json", help= "Path to JSON report")
    run.add_argument("--fail-fast", action= "store_true", help= "Stop after first failing image.") # If present, it sets args.fail_fast = True
    run.add_argument("--limit", type= int, help= "Limit number of images for quick runs")
    
    return p

def cmd_run(args):
    fail_fast = args.fail_fast
    model = VisionLanguageModel(Settings())
    logger.info(f"Loading model {Settings.model_id}")
    model.load()
    images = collect_images(args.images_dir)
    if args.limit:
        images = images[:args.limit]
    logger.info(f"Found {len(images)} images.")
    
    guidelines = default_guidelines()
    results = batch_check(model, images, guidelines, fail_fast)
    write_json_report(results, args.output)
    summary = summarize(results)
    logger.info(f"Summary: {asdict(summary)}")
    logger.info(f"Report written to {args.output}")

def main(argv = None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
    if args.command == "run":
        cmd_run(args)
    return 1

if __name__ == "__main__":
    main()
    
    
    