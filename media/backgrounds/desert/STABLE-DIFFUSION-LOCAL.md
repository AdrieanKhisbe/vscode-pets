# Stable Diffusion Local Setup - Desert Theme Generation

## Overview

Using Stable Diffusion locally is FREE and gives you full control, but requires initial setup.

---

## Option 1: Automatic1111 WebUI (Recommended)

### Installation

```bash
# Clone the repository
git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui
cd stable-diffusion-webui

# Run setup (will download dependencies and base model)
# On macOS:
./webui.sh

# On Linux:
./webui.sh

# On Windows:
webui-user.bat
```

First run will take 10-30 minutes (downloads ~4GB model).

### Getting a Pixel Art Model

For best results, download a pixel art specific model:

**Recommended Models:**

1. **Pixel Art Diffusion XL** (Best quality)
   - Visit: https://civitai.com/models/120096/pixel-art-diffusion-xl
   - Download the `.safetensors` file
   - Place in: `stable-diffusion-webui/models/Stable-diffusion/`

2. **Pixel Art XL** (Alternative)
   - Visit: https://civitai.com/models/258358/pixel-art-xl
   - Download and place in same folder

3. **16-bit Style** (Lightweight)
   - Visit: https://civitai.com/models/91754/16-bit-scene-style
   - Good for retro game backgrounds

### Starting the WebUI with API

```bash
cd stable-diffusion-webui
./webui.sh --api --listen
```

This starts:
- Web interface at: http://127.0.0.1:7860
- API endpoint at: http://127.0.0.1:7860/sdapi/v1/

---

## Generation Methods

### Method 1: Using the Web UI (Manual)

1. Open http://127.0.0.1:7860 in browser
2. Select your pixel art model from dropdown at top
3. Enter prompt in text box
4. Set parameters:
   - Width: 1920
   - Height: 1080
   - Steps: 20-30
   - CFG Scale: 7
   - Sampling method: DPM++ 2M Karras (good for pixel art)
5. Click Generate
6. Save image

**Prompts to use:** (from AI-GENERATION-PROMPTS.md)

```
Background Light:
pixel art desert landscape, side-scrolling game background, bright midday sun,
rolling sand dunes with texture, distant rock formations and mesas,
warm color palette, golden yellows, sandy oranges, tan browns,
clear blue sky, retro gaming style, 2D platformer aesthetic, clean pixel art

Negative: blurry, 3d, realistic, photograph, complex, busy
```

### Method 2: Using the API (Automated)

Create a Python script to generate all images:

```bash
cat > generate_with_sd_local.py << 'EOF'
import requests
import json
import base64
from PIL import Image
import io

# API endpoint
url = "http://127.0.0.1:7860"

def generate_image(prompt, negative_prompt, filename_base, index, total):
    """Generate image using local Stable Diffusion API"""

    print(f"[{index}/{total}] Generating {filename_base}...")

    payload = {
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "steps": 30,
        "cfg_scale": 7,
        "width": 1920,
        "height": 1080,
        "sampler_name": "DPM++ 2M Karras",
        "save_images": False,
        "send_images": True
    }

    try:
        response = requests.post(f"{url}/sdapi/v1/txt2img", json=payload)
        response.raise_for_status()

        r = response.json()

        # Decode base64 image
        image_data = base64.b64decode(r['images'][0])
        img = Image.open(io.BytesIO(image_data))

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

    except Exception as e:
        print(f"  ERROR: {str(e)}")
        return False

# Check if API is running
try:
    response = requests.get(f"{url}/sdapi/v1/sd-models")
    print("✓ Stable Diffusion API is running")
    print(f"✓ Available models: {len(response.json())}")
    print("")
except:
    print("ERROR: Stable Diffusion WebUI is not running!")
    print("Please start it with: ./webui.sh --api")
    exit(1)

# Common negative prompt
negative = "blurry, 3d, realistic, photograph, complex, busy, high detail, modern, photorealistic"

success = 0
total = 4

# 1. Background Light
if generate_image(
    "pixel art desert landscape, side-scrolling game background, bright sunny day, "
    "rolling sand dunes in foreground, distant rock formations and mesas on horizon, "
    "warm golden yellow sand, sandy orange tones, clear blue sky gradient, "
    "retro 16-bit gaming style, clean pixel art, horizontal view, simple composition",
    negative,
    "background-light",
    1, total
):
    success += 1

# 2. Background Dark
if generate_image(
    "pixel art desert landscape, side-scrolling game background, twilight night scene, "
    "rolling sand dunes in foreground, dark silhouettes of rock formations on horizon, "
    "starry night sky with stars, deep purple and dark blue color palette, "
    "moonlit sand with cool tones, retro 16-bit gaming style, clean pixel art, "
    "horizontal view, atmospheric, simple composition",
    negative,
    "background-dark",
    2, total
):
    success += 1

# 3. Foreground Light
if generate_image(
    "pixel art desert foreground elements, saguaro cacti, prickly pear cactus, "
    "small palm trees, desert grass tufts, small rocks, scattered plants across canvas, "
    "green and brown color palette, isolated game sprites, "
    "retro 16-bit style, clean pixel art, transparent background, simple shapes",
    negative + ", background, sky, sand, ground, connected elements, landscape",
    "foreground-light",
    3, total
):
    success += 1

# 4. Foreground Dark
if generate_image(
    "pixel art desert foreground elements at night, dark saguaro cacti silhouettes, "
    "palm tree shadows, small rocks, desert plants, scattered across canvas, "
    "dark green and dark brown color palette, isolated game sprites, "
    "retro 16-bit style, clean pixel art, transparent background, simple shapes",
    negative + ", background, sky, sand, ground, bright colors, connected elements, landscape",
    "foreground-dark",
    4, total
):
    success += 1

print("="*50)
print(f"Generation Complete: {success}/{total} successful")
print("="*50)

if success == total:
    print("\n✓ All 16 images generated successfully!")
else:
    print(f"\n⚠ Warning: Only {success}/{total} images generated")

EOF

chmod +x generate_with_sd_local.py
```

### Run the script:

```bash
# Make sure SD WebUI is running first!
# In one terminal:
cd stable-diffusion-webui
./webui.sh --api

# In another terminal (in the desert folder):
cd /path/to/vscode-pets/media/backgrounds/desert
python3 generate_with_sd_local.py
```

---

## Method 3: Using curl (Single images)

```bash
# Example: Generate background light
curl -X POST http://127.0.0.1:7860/sdapi/v1/txt2img \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "pixel art desert landscape, sunny day, sand dunes, retro gaming style",
    "negative_prompt": "blurry, 3d, realistic",
    "width": 1920,
    "height": 1080,
    "steps": 30,
    "cfg_scale": 7
  }' > response.json

# Extract and decode image
cat response.json | jq -r '.images[0]' | base64 -d > output.png
```

---

## Optimizing Results

### Best Settings for Pixel Art:

- **Sampler:** DPM++ 2M Karras or Euler a
- **Steps:** 20-30 (more doesn't always help)
- **CFG Scale:** 6-8 (7 is sweet spot)
- **Clip Skip:** 2 (if available in model)

### If Results Are Too Detailed/Realistic:

Add to negative prompt:
```
high detail, photorealistic, complex shading, gradient, smooth, anti-aliased
```

### If Colors Are Wrong:

- Lower CFG scale to 5-6
- Use img2img with color reference
- Adjust in post-processing (Piskel)

### Creating Pixel Art Effect:

If your model doesn't produce true pixel art:

1. Generate at higher resolution (2560x1440)
2. Downscale to 640x360 (nearest neighbor)
3. Upscale back to 1920x1080 (nearest neighbor)
4. This forces pixelation

**Python script for this:**
```python
from PIL import Image

img = Image.open("generated.png")
# Downscale
small = img.resize((640, 360), Image.NEAREST)
# Upscale
pixelated = small.resize((1920, 1080), Image.NEAREST)
pixelated.save("pixelated.png")
```

---

## Troubleshooting

### "CUDA out of memory"
- Lower resolution temporarily: try 1280x720
- Reduce batch size
- Close other applications

### "Model not found"
- Make sure `.safetensors` file is in `models/Stable-diffusion/`
- Restart WebUI
- Select model from dropdown in web interface

### Images not pixel art style
- Download a pixel art specific model (see above)
- Use the pixelation technique
- Adjust prompts to emphasize "clean pixel art, 16-bit, retro"

### API not responding
- Check WebUI is started with `--api` flag
- Try: `curl http://127.0.0.1:7860/sdapi/v1/sd-models`
- Check no firewall blocking localhost

---

## Complete Workflow

```bash
# 1. Install and start SD WebUI
cd stable-diffusion-webui
./webui.sh --api

# 2. Download pixel art model (one-time)
# Visit https://civitai.com/models/120096/pixel-art-diffusion-xl
# Download and place in models/Stable-diffusion/

# 3. In new terminal, go to desert folder
cd /path/to/vscode-pets/media/backgrounds/desert

# 4. Run generation script
python3 generate_with_sd_local.py

# 5. Wait ~5-10 minutes for all 4 images to generate

# 6. Review and refine in Piskel if needed
```

---

## Comparison: Replicate vs Local SD

| Aspect | Replicate | Local SD |
|--------|-----------|----------|
| **Cost** | ~$0.04 | Free |
| **Speed** | ~1-2 min/image | ~2-3 min/image* |
| **Setup Time** | 2 minutes | 30-60 minutes |
| **Quality** | Excellent | Excellent (with right model) |
| **Internet** | Required | Optional (after setup) |
| **Disk Space** | None | ~8-15 GB |
| **Control** | Limited | Full control |

*Depends on GPU. CPU-only: 10-30 min/image

---

## Quick Reference: File Locations

After installation, you'll have:
```
stable-diffusion-webui/
├── models/
│   └── Stable-diffusion/        # Put .safetensors models here
├── outputs/                      # Generated images (if saved)
├── webui.sh                      # Start script (macOS/Linux)
└── webui-user.bat               # Start script (Windows)
```

Your vscode-pets desert images:
```
vscode-pets/media/backgrounds/desert/
├── generate_with_sd_local.py    # Generation script
├── background-light-*.png        # Generated images
├── background-dark-*.png
├── foreground-light-*.png
└── foreground-dark-*.png
```

---

## Tips for Best Results

1. **Use a pixel art model** - Standard SD models won't give you the retro look
2. **Start with web UI** - Test prompts manually first
3. **Iterate on prompts** - Adjust if results don't match vision
4. **Post-process** - Use Piskel to refine colors and remove backgrounds
5. **Save settings** - Once you get good results, save the parameters

Good luck with your installation! Let me know once SD is running and I can help you generate the images.
