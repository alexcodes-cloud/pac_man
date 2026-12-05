import argparse
from pathlib import Path
from PIL import Image


def resize_image(input_path, output_path, width, height):
    input_path = Path(input_path)
    output_path = Path(output_path)

    if not input_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    if input_path.resolve() == output_path.resolve():
        raise ValueError("Input and output paths must be different.")

    with Image.open(input_path) as image:
        resized = image.resize(
            (width, height),
            Image.Resampling.LANCZOS
        )

        if output_path.suffix.lower() in (".jpg", ".jpeg"):
            resized = resized.convert("RGB")

        resized.save(output_path)

    print(f"Resized: {input_path} -> {output_path}")
    print(f"Dimensions: {width}x{height}")


def main():
    parser = argparse.ArgumentParser(
        description="Resize an image while preserving its file format."
    )

    parser.add_argument("input", help="Input image path")
    parser.add_argument("output", help="Output image path")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)

    args = parser.parse_args()

    if args.width <= 0 or args.height <= 0:
        parser.error("Width and height must be positive.")

    resize_image(
        args.input,
        args.output,
        args.width,
        args.height
    )


if __name__ == "__main__":
    main()