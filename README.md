# PyWEBP2JPG

This script batch converts `.webp` files to `.jpg` in the same directory. By default, it deletes each source WebP after successfully saving its JPG.

## Requirements
- Python 3.7+
- Pillow (`pip install Pillow`)

## Usage
1. Install dependencies:
   ```powershell
   pip install Pillow
   ```
2. Run the script, specifying the path to the directory with .webp files. Optionally, you can specify JPG quality (0-95, default is 85):
   ```powershell
   python main.py "path\to\your\directory" [quality] [--keepwebp]
   ```

3. Use `--keepwebp` to keep both the source WebP and the converted JPG.
   ```powershell
   python main.py "path\to\your\directory" --keepwebp
   ```
