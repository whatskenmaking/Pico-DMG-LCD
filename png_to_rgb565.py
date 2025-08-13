#!/usr/bin/env python3
"""
Convert PNG image to RGB565 C array for ST7789 display
Usage: python3 png_to_rgb565.py input.png output.h
"""

import sys
from PIL import Image
import os

def rgb888_to_rgb565(r, g, b):
    """Convert 24-bit RGB to 16-bit RGB565"""
    return ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)

def bgr888_to_rgb565(r, g, b):
    """Convert 24-bit RGB to 16-bit RGB565 with BGR order (swap R and B)"""
    return ((b & 0xF8) << 8) | ((g & 0xFC) << 3) | (r >> 3)

def png_to_rgb565_array(png_path, output_path, array_name=None, use_bgr=False):
    """Convert PNG to RGB565 C array"""
    
    # Open and convert image
    try:
        img = Image.open(png_path)
        img = img.convert('RGB')  # Ensure RGB format
    except Exception as e:
        print(f"Error opening image: {e}")
        return False
    
    width, height = img.size
    pixels = img.load()
    
    # Generate array name from filename if not provided
    if array_name is None:
        array_name = os.path.splitext(os.path.basename(png_path))[0]
        array_name = array_name.replace('-', '_').replace(' ', '_')
    
    # Generate C header file
    with open(output_path, 'w') as f:
        f.write(f"// Generated from {os.path.basename(png_path)}\n")
        f.write(f"// Image size: {width}x{height} pixels\n")
        f.write(f"// Color format: {'BGR' if use_bgr else 'RGB'}565\n\n")
        f.write("#pragma once\n")
        f.write("#include <cstdint>\n\n")
        f.write(f"#define {array_name.upper()}_WIDTH {width}\n")
        f.write(f"#define {array_name.upper()}_HEIGHT {height}\n\n")
        f.write(f"const uint16_t {array_name}_data[{width * height}] = {{\n")
        
        # Convert pixels to RGB565
        for y in range(height):
            f.write("    ")
            for x in range(width):
                r, g, b = pixels[x, y]
                if use_bgr:
                    rgb565 = bgr888_to_rgb565(r, g, b)
                else:
                    rgb565 = rgb888_to_rgb565(r, g, b)
                f.write(f"0x{rgb565:04X}")
                
                if y * width + x < width * height - 1:
                    f.write(", ")
                
                # Line break every 8 pixels for readability
                if (x + 1) % 8 == 0 and x < width - 1:
                    f.write("\n    ")
            
            if y < height - 1:
                f.write("\n")
        
        f.write("\n};\n")
    
    print(f"Successfully converted {png_path} to {output_path}")
    print(f"Image dimensions: {width}x{height}")
    print(f"Total pixels: {width * height}")
    print(f"Array name: {array_name}_data")
    print(f"Color format: {'BGR' if use_bgr else 'RGB'}565")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 3 or len(sys.argv) > 4:
        print("Usage: python3 png_to_rgb565.py input.png output.h [--bgr]")
        print("  --bgr: Use BGR color order instead of RGB")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    use_bgr = len(sys.argv) == 4 and sys.argv[3] == "--bgr"
    
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found")
        sys.exit(1)
    
    png_to_rgb565_array(input_file, output_file, None, use_bgr)
