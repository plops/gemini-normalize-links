import argparse
import sys
from loguru import logger
from .parser import convert_to_markdown_list


def setup_logging():
    """Sets up logging to the console with UTC timestamps in ISO format."""
    logger.remove()  # Remove default handler
    logger.add(
        sys.stderr,
        format="{time:YYYY-MM-DDTHH:mm:ss.SSSZ} | {level: <8} | {name}:{function}:{line} - {message}",
        level="INFO",
        colorize=True,  # Set to True for color in terminals that support it
    )


def main():
    """Main function for the command-line interface."""
    setup_logging()
    logger.info("Starting link normalization process.")
    parser = argparse.ArgumentParser(
        description="Convert an HTML file with Google redirect links to a clean Markdown list."
    )
    parser.add_argument(
        "input_file",
        nargs="?",
        type=argparse.FileType("r"),
        default=sys.stdin,
        help="Path to the input HTML file (reads from stdin if not provided).",
    )
    parser.add_argument(
        "--youtube",
        action="store_true",
        help="Format links for YouTube descriptions with reference numbers.",
    )
    args = parser.parse_args()

    try:
        html_content = args.input_file.read()
        markdown_output = convert_to_markdown_list(
            html_content, youtube_format=args.youtube
        )
        print(markdown_output)
        logger.info("Successfully generated Markdown output.")
    except Exception as e:
        logger.exception("An error occurred during processing.")
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)
    finally:
        if args.input_file is not sys.stdin:
            args.input_file.close()


if __name__ == "__main__":
    main()
