from PIL import Image
import os

def convert_webp_to_jpg(input_file, output_file, quality=85):
    """Converts a WebP image to JPG with quality control and error handling.

    Args:
        input_file (str): Path to the input WebP image.
        output_file (str): Path to the output JPG image.
        quality (int, optional): Quality level for JPG compression (0-95). Defaults to 85.

    Returns:
        bool: Whether the JPG was saved successfully.
    """

    try:
        # Check if input file exists
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file '{input_file}' does not exist.")

        # Open the WebP image
        with Image.open(input_file) as img:
            # Convert to RGB mode if necessary
            if img.mode == 'CMYK':
                img = img.convert('RGB')

            # Save as JPG with quality control
            img.save(output_file, 'JPEG', quality=quality)

        print(f"Conversion successful! Image saved to: {output_file}")
        return True

    except (FileNotFoundError, IOError) as e:
        print(f"Error converting image: {e}")
        return False


def batch_convert_webp_to_jpg(source_dir, quality, keepwebp=False):
    # converted_dir = os.path.join(source_dir, 'converted')
    # os.makedirs(converted_dir, exist_ok=True)
    converted_dir = source_dir

    for filename in os.listdir(source_dir):
        if filename.lower().endswith('.webp'):
            input_path = os.path.join(source_dir, filename)
            output_filename = os.path.splitext(filename)[0] + '.jpg'
            output_path = os.path.join(converted_dir, output_filename)
            converted = convert_webp_to_jpg(input_path, output_path, quality)
            if converted and not keepwebp:
                try:
                    os.remove(input_path)
                except OSError as e:
                    print(f"Error removing source WebP '{input_path}': {e}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Batch convert .webp images to .jpg in specified directory.")
    parser.add_argument('source', type=str, help='Path to directory with .webp files')
    parser.add_argument('quality', nargs='?', default=85, type=int, help='Quality level for JPG compression (0-95)')
    parser.add_argument('--keepwebp', action='store_true', help='Keep source WebP files after conversion')
    args = parser.parse_args()
    batch_convert_webp_to_jpg(args.source, args.quality, keepwebp=args.keepwebp)
