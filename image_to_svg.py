import argparse
import os
import sys

try:
    import vtracer
except ImportError:
    print("Error: The 'vtracer' package is not installed.")
    print("Please install it by running: pip install vtracer")
    sys.exit(1)

def convert_to_svg(input_path, output_path=None, is_binary=False, mode="spline", preset="default"):
    """
    Convert a raster image (PNG, JPG) to a high-quality SVG using vtracer.
    
    Args:
        input_path (str): Path to the input image file.
        output_path (str): Path to the output SVG file.
        is_binary (bool): True for black and white, False for color.
        mode (str): "spline", "polygon", or "none". "spline" gives smooth curves.
        preset (str): "default", "logo", "photo" presets for different tweaking.
    """
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' not found.")
        sys.exit(1)

    if output_path is None:
        base_name = os.path.splitext(input_path)[0]
        output_path = f"{base_name}.svg"

    print(f"\nProcessing: '{input_path}' -> '{output_path}'")
    
    # Configure variables based on presets to get high quality web graphics
    colormode = "binary" if is_binary else "color"
    hierarchical = "stacked" # Better for most web vector graphics
    
    # Default settings (good for general graphics)
    filter_speckle = 2        # Lower value keeps small details (reduced from 4)
    color_precision = 8       # Higher value keeps more accurate colors (increased to 8)
    layer_difference = 16     # 1-128
    corner_threshold = 60
    length_threshold = 3.5    # Lower value catches smaller shapes
    splice_threshold = 45
    path_precision = 8

    if preset == "logo":
        # Flat graphics, logos, illustrations (reduce noise, sharper)
        filter_speckle = 4    
        color_precision = 8       
        layer_difference = 32     
        corner_threshold = 60
        length_threshold = 4.0
        splice_threshold = 45
        path_precision = 8
    elif preset == "photo":
        # Photos or highly detailed graphics
        filter_speckle = 1    # Minimal speckle filtering to avoid dropping small details
        color_precision = 8   # Max color precision
        layer_difference = 4  # Very sensitive to layer differences
        corner_threshold = 60
        length_threshold = 3.5
        splice_threshold = 45
        path_precision = 8

    print(f"Settings mode: [Color: {colormode}] [Curve: {mode}] [Preset: {preset}]")
    print("Converting... this might take a few seconds.")

    try:
        # Process the image
        vtracer.convert_image_to_svg_py(
            input_path,
            output_path,
            colormode=colormode,
            hierarchical=hierarchical,
            mode=mode,
            filter_speckle=filter_speckle,
            color_precision=color_precision,
            layer_difference=layer_difference,
            corner_threshold=corner_threshold,
            length_threshold=length_threshold,
            max_iterations=10,
            splice_threshold=splice_threshold,
            path_precision=path_precision
        )
        print("✅ Conversion successfully completed!")
        print(f"💾 Saved high-quality SVG to: {output_path}\n")
    except Exception as e:
        print(f"\n❌ An error occurred during conversion: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert an image (PNG/JPG) to a high-quality SVG format for websites.")
    parser.add_argument("input", help="Path to the input image (e.g., logo.png, graphic.jpg)")
    parser.add_argument("-o", "--output", help="Path to save the output SVG (optional). If not provided, it uses the input's name.", default=None)
    parser.add_argument("-b", "--binary", help="Use black and white mode instead of full color.", action="store_true")
    parser.add_argument("-m", "--mode", help="Curve fitting mode: 'spline' (smooth curves - best for art) or 'polygon' (sharp edges - best for pixel art).", default="spline", choices=["spline", "polygon", "none"])
    parser.add_argument("-p", "--preset", help="Quality tuning preset: 'logo' (flat graphics/logos), 'photo' (highly detailed), or 'default' (balanced).", default="default", choices=["default", "logo", "photo"])
    
    args = parser.parse_args()
    
    convert_to_svg(
        args.input, 
        args.output, 
        is_binary=args.binary, 
        mode=args.mode,
        preset=args.preset
    )
