#!/bin/bash

# Desert Theme Image Generator
# Requires: pip install replicate pillow requests
# Set: export REPLICATE_API_TOKEN='your-token'

set -e  # Exit on error

echo "========================================="
echo "Desert Theme Image Generator"
echo "========================================="
echo ""

# Check if REPLICATE_API_TOKEN is set
if [ -z "$REPLICATE_API_TOKEN" ]; then
    echo "ERROR: REPLICATE_API_TOKEN environment variable not set"
    echo ""
    echo "Please get your API token from: https://replicate.com/account/api-tokens"
    echo "Then run: export REPLICATE_API_TOKEN='your-token-here'"
    exit 1
fi

# Check if required Python packages are installed
python3 -c "import replicate" 2>/dev/null || {
    echo "ERROR: 'replicate' package not installed"
    echo "Please run: pip install replicate"
    exit 1
}

python3 -c "import PIL" 2>/dev/null || {
    echo "ERROR: 'pillow' package not installed"
    echo "Please run: pip install pillow"
    exit 1
}

python3 -c "import requests" 2>/dev/null || {
    echo "ERROR: 'requests' package not installed"
    echo "Please run: pip install requests"
    exit 1
}

echo "All dependencies satisfied ✓"
echo ""
echo "Generating 4 base images (this will take a few minutes)..."
echo "Estimated cost: ~$0.04 USD"
echo ""

python3 << 'PYTHON_SCRIPT'
import replicate
import requests
from PIL import Image
import io
import time

def generate_and_resize(prompt, negative, filename_base, index, total):
    """Generate image and create all size variants"""

    print(f"[{index}/{total}] Generating {filename_base}...")

    try:
        # Generate at large size using pixel art model
        output = replicate.run(
            "nerijs/pixel-art-xl:latest",
            input={
                "prompt": prompt,
                "negative_prompt": negative,
                "width": 1920,
                "height": 1080,
                "num_inference_steps": 30,
                "guidance_scale": 7.5
            }
        )

        # Download
        url = output[0] if isinstance(output, list) else output
        print(f"  Downloading from Replicate...")
        img_data = requests.get(url).content
        img = Image.open(io.BytesIO(img_data))

        # Save all sizes with nearest neighbor sampling for pixel art
        sizes = {
            'large': (1920, 1080),
            'medium': (1280, 720),
            'small': (640, 360),
            'nano': (320, 180)
        }

        for size_name, (width, height) in sizes.items():
            resized = img.resize((width, height), Image.NEAREST)
            output_file = f"{filename_base}-{size_name}.png"
            resized.save(output_file, 'PNG')
            print(f"  ✓ Saved: {output_file}")

        print(f"  Completed {filename_base}!")
        print("")

        return True

    except Exception as e:
        print(f"  ERROR generating {filename_base}: {str(e)}")
        return False

# Common negative prompt
negative_prompt = "blurry, 3d, realistic, photograph, complex, busy, high detail, modern, photorealistic"

success_count = 0
total_images = 4

# 1. Background Light
if generate_and_resize(
    "pixel art desert landscape, side-scrolling game background, bright sunny day, "
    "rolling sand dunes in foreground, distant rock formations and mesas on horizon, "
    "warm golden yellow sand, sandy orange tones, clear blue sky gradient, "
    "retro 16-bit gaming style, clean pixel art, horizontal view, simple composition",
    negative_prompt,
    "background-light",
    1, total_images
):
    success_count += 1

time.sleep(1)  # Brief pause between requests

# 2. Background Dark
if generate_and_resize(
    "pixel art desert landscape, side-scrolling game background, twilight night scene, "
    "rolling sand dunes in foreground, dark silhouettes of rock formations on horizon, "
    "starry night sky with stars, deep purple and dark blue color palette, "
    "moonlit sand with cool tones, retro 16-bit gaming style, clean pixel art, "
    "horizontal view, atmospheric, simple composition",
    negative_prompt,
    "background-dark",
    2, total_images
):
    success_count += 1

time.sleep(1)

# 3. Foreground Light
if generate_and_resize(
    "pixel art desert foreground elements, saguaro cacti, prickly pear cactus, "
    "small palm trees, desert grass tufts, small rocks, scattered plants across canvas, "
    "green and brown color palette, isolated game sprites, "
    "retro 16-bit style, clean pixel art, transparent background, simple shapes",
    negative_prompt + ", background, sky, sand, ground, connected elements, landscape",
    "foreground-light",
    3, total_images
):
    success_count += 1

time.sleep(1)

# 4. Foreground Dark
if generate_and_resize(
    "pixel art desert foreground elements at night, dark saguaro cacti silhouettes, "
    "palm tree shadows, small rocks, desert plants, scattered across canvas, "
    "dark green and dark brown color palette, isolated game sprites, "
    "retro 16-bit style, clean pixel art, transparent background, simple shapes",
    negative_prompt + ", background, sky, sand, ground, bright colors, connected elements, landscape",
    "foreground-dark",
    4, total_images
):
    success_count += 1

print("========================================")
print(f"Generation Complete: {success_count}/{total_images} successful")
print("========================================")
print("")

if success_count == total_images:
    print("✓ All 16 images generated successfully!")
    print("")
    print("Files created:")
    print("  - background-light-{nano,small,medium,large}.png")
    print("  - background-dark-{nano,small,medium,large}.png")
    print("  - foreground-light-{nano,small,medium,large}.png")
    print("  - foreground-dark-{nano,small,medium,large}.png")
    print("")
    print("IMPORTANT NEXT STEPS:")
    print("1. Open foreground images in Piskel (https://www.piskelapp.com/)")
    print("2. Remove any background (should be transparent)")
    print("3. Adjust colors if needed to match the palette")
    print("4. Test the theme in vscode-pets!")
else:
    print(f"⚠ Warning: Only {success_count}/{total_images} images generated successfully")
    print("Please check the errors above and try again")

PYTHON_SCRIPT

echo ""
echo "Script finished!"
