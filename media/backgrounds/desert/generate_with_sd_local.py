#!/usr/bin/env python3
"""
Desert Theme Generator - Local Stable Diffusion
Requires: Stable Diffusion WebUI running with --api flag
Install: pip install requests pillow
"""

import requests
import json
import base64
from PIL import Image
import io
import sys

# API endpoint
API_URL = "http://127.0.0.1:7860"

def check_api():
    """Check if Stable Diffusion API is running"""
    try:
        response = requests.get(f"{API_URL}/sdapi/v1/sd-models", timeout=5)
        models = response.json()
        print("✓ Stable Diffusion API is running")
        print(f"✓ Available models: {len(models)}")
        if models:
            print(f"  Current model: {models[0].get('model_name', 'unknown')}")
        print("")
        return True
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to Stable Diffusion WebUI!")
        print("")
        print("Please start it first:")
        print("  cd stable-diffusion-webui")
        print("  ./webui.sh --api")
        print("")
        return False
    except Exception as e:
        print(f"ERROR: {str(e)}")
        return False

def generate_image(prompt, negative_prompt, filename_base, index, total):
    """Generate image using local Stable Diffusion API"""

    print(f"[{index}/{total}] Generating {filename_base}...")
    print(f"  Prompt: {prompt[:80]}...")

    payload = {
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "steps": 30,
        "cfg_scale": 7,
        "width": 1920,
        "height": 1080,
        "sampler_name": "DPM++ 2M Karras",
        "save_images": False,
        "send_images": True,
        "restore_faces": False,
        "enable_hr": False
    }

    try:
        response = requests.post(
            f"{API_URL}/sdapi/v1/txt2img",
            json=payload,
            timeout=300  # 5 minute timeout
        )
        response.raise_for_status()

        r = response.json()

        if not r.get('images'):
            print(f"  ERROR: No images in response")
            return False

        # Decode base64 image
        image_data = base64.b64decode(r['images'][0])
        img = Image.open(io.BytesIO(image_data))

        print(f"  Downloaded image: {img.size[0]}x{img.size[1]}")

        # Save all size variants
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

    except requests.exceptions.Timeout:
        print(f"  ERROR: Request timed out (generation took too long)")
        print(f"  Try reducing image size or steps")
        return False
    except requests.exceptions.RequestException as e:
        print(f"  ERROR: Request failed: {str(e)}")
        return False
    except Exception as e:
        print(f"  ERROR: {str(e)}")
        return False

def main():
    print("="*60)
    print("Desert Theme Generator - Local Stable Diffusion")
    print("="*60)
    print("")

    # Check if API is running
    if not check_api():
        sys.exit(1)

    print("Starting generation...")
    print("This will take approximately 10-15 minutes depending on your GPU")
    print("")

    # Common negative prompt
    negative = "blurry, 3d, realistic, photograph, complex, busy, high detail, modern, photorealistic, smooth, gradient, anti-aliased"

    success_count = 0
    total_images = 4

    # 1. Background Light
    if generate_image(
        "pixel art desert landscape, side-scrolling game background, bright sunny day, "
        "rolling sand dunes in foreground, distant rock formations and mesas on horizon, "
        "warm golden yellow sand, sandy orange tones, clear blue sky gradient, "
        "retro 16-bit gaming style, clean pixel art, horizontal view, simple composition, "
        "game environment, platformer background",
        negative,
        "background-light",
        1, total_images
    ):
        success_count += 1

    # 2. Background Dark
    if generate_image(
        "pixel art desert landscape, side-scrolling game background, twilight night scene, "
        "rolling sand dunes in foreground, dark silhouettes of rock formations on horizon, "
        "starry night sky with stars, deep purple and dark blue color palette, "
        "moonlit sand with cool tones, retro 16-bit gaming style, clean pixel art, "
        "horizontal view, atmospheric, simple composition, game environment",
        negative,
        "background-dark",
        2, total_images
    ):
        success_count += 1

    # 3. Foreground Light
    if generate_image(
        "pixel art desert foreground elements, saguaro cacti, prickly pear cactus, "
        "small palm trees, desert grass tufts, small rocks, scattered plants across canvas, "
        "green and brown color palette, isolated game sprites, separate elements, "
        "retro 16-bit style, clean pixel art, simple shapes, game assets",
        negative + ", background, sky, sand, ground, connected elements, landscape, horizon",
        "foreground-light",
        3, total_images
    ):
        success_count += 1

    # 4. Foreground Dark
    if generate_image(
        "pixel art desert foreground elements at night, dark saguaro cacti silhouettes, "
        "palm tree shadows, small rocks, desert plants, scattered across canvas, "
        "dark green and dark brown color palette, isolated game sprites, separate elements, "
        "retro 16-bit style, clean pixel art, simple shapes, game assets",
        negative + ", background, sky, sand, ground, bright colors, connected elements, landscape, horizon",
        "foreground-dark",
        4, total_images
    ):
        success_count += 1

    print("="*60)
    print(f"Generation Complete: {success_count}/{total_images} successful")
    print("="*60)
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
        print("1. Review images - they may need pixelation effect")
        print("2. Open foreground images in Piskel")
        print("3. Remove backgrounds (make transparent)")
        print("4. Apply pixelation if needed (resize down then up)")
        print("5. Adjust colors to match palette in README.md")
        print("6. Test the theme in vscode-pets!")
    else:
        print(f"⚠ Warning: Only {success_count}/{total_images} images generated")
        print("Please check the errors above and try again")
        print("")
        print("Common issues:")
        print("- SD WebUI not running with --api flag")
        print("- Wrong model selected (try a pixel art model)")
        print("- GPU memory issues (try reducing resolution)")

if __name__ == "__main__":
    main()
