# CLI Tools for AI Image Generation

## Option 1: Stable Diffusion (Local - FREE)

### ComfyUI-CLI (Recommended for local generation)
```bash
# Install
pip install comfy-cli

# Setup (one-time)
comfy install

# Generate image
comfy run --prompt "your prompt here" --output output.png
```

### Automatic1111 WebUI API
```bash
# Install (one-time)
git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui
cd stable-diffusion-webui
./webui.sh --api

# Use with curl (in another terminal)
curl -X POST http://127.0.0.1:7860/sdapi/v1/txt2img \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "pixel art desert landscape, 16-bit style",
    "negative_prompt": "blurry, 3d, realistic",
    "width": 1920,
    "height": 1080,
    "steps": 30,
    "cfg_scale": 7
  }' | jq -r '.images[0]' | base64 -d > output.png
```

### SD-WebUI-CLI (Wrapper)
```bash
# Install
npm install -g sd-webui-cli

# Generate
sd-webui generate \
  --prompt "pixel art desert landscape" \
  --width 1920 \
  --height 1080 \
  --output background-light-large.png
```

---

## Option 2: OpenAI DALL-E (Paid API)

### Using OpenAI CLI
```bash
# Install
pip install openai

# Set API key (get from https://platform.openai.com/api-keys)
export OPENAI_API_KEY='your-api-key-here'

# Create Python script: generate.py
cat > generate.py << 'EOF'
import openai
import requests
import sys

prompt = sys.argv[1] if len(sys.argv) > 1 else "pixel art desert landscape"
output = sys.argv[2] if len(sys.argv) > 2 else "output.png"

response = openai.images.generate(
    model="dall-e-3",
    prompt=prompt,
    size="1792x1024",  # closest to 1920x1080
    quality="standard",
    n=1,
)

image_url = response.data[0].url
img_data = requests.get(image_url).content
with open(output, 'wb') as f:
    f.write(img_data)
print(f"Image saved to {output}")
EOF

# Generate
python generate.py "pixel art desert landscape, sunny day" background-light.png
```

**Cost:** ~$0.040 per image (DALL-E 3 standard)

---

## Option 3: Replicate API (Easiest Paid Option)

### Using Replicate CLI
```bash
# Install
npm install -g replicate

# Or with pip
pip install replicate

# Set API key (get from https://replicate.com/account/api-tokens)
export REPLICATE_API_TOKEN='your-token-here'

# Generate using SDXL
replicate run stability-ai/sdxl:latest \
  prompt="pixel art desert landscape, 16-bit style, game background" \
  negative_prompt="blurry, 3d, realistic" \
  width=1920 \
  height=1080 \
  > output.png

# Or using a pixel art specific model
replicate run nerijs/pixel-art-xl:latest \
  prompt="desert landscape, sand dunes, cacti, game background" \
  width=1920 \
  height=1080 \
  > output.png
```

**Cost:** ~$0.0025 per image (SDXL), very affordable

---

## Option 4: Midjourney (No Official CLI, but workarounds)

### Using midjourney-api (Unofficial)
```bash
# Install
npm install -g midjourney-api-cli

# Setup requires Discord bot token (complex setup)
# Alternative: Use web automation
```

**Better option:** Use Midjourney Discord bot directly via browser automation

---

## Recommended Setup for This Project

### For Best Quality (Paid, ~$0.16 total):
```bash
# Install Replicate
pip install replicate
export REPLICATE_API_TOKEN='your-token'

# Create generation script
cat > generate_desert_images.py << 'EOF'
import replicate
import requests
import os

# Prompts from AI-GENERATION-PROMPTS.md
prompts = {
    "background-light": """pixel art desert landscape, side-scrolling game background,
    bright midday sun, rolling sand dunes, distant mesas, warm golden yellows,
    sandy oranges, clear blue sky, retro 16-bit gaming style, clean pixel art""",

    "background-dark": """pixel art desert landscape, twilight night, rolling sand dunes,
    distant rock silhouettes, starry sky, cool deep purples, dark blues,
    retro 16-bit gaming style, clean pixel art""",

    "foreground-light": """pixel art desert plants, saguaro cacti, palm trees, rocks,
    transparent background, green and brown tones, isolated elements,
    retro 16-bit game sprites""",

    "foreground-dark": """pixel art desert plants at night, dark cacti silhouettes,
    palm trees, transparent background, deep greens, dark browns,
    retro 16-bit game sprites"""
}

negative = "blurry, 3d, realistic, photograph, complex, busy"

for name, prompt in prompts.items():
    print(f"Generating {name}...")
    output = replicate.run(
        "nerijs/pixel-art-xl:latest",
        input={
            "prompt": prompt,
            "negative_prompt": negative,
            "width": 1920,
            "height": 1080
        }
    )

    # Download image
    if isinstance(output, list):
        url = output[0]
    else:
        url = output

    img_data = requests.get(url).content
    filename = f"{name}-large.png"
    with open(filename, 'wb') as f:
        f.write(img_data)
    print(f"Saved: {filename}")
EOF

# Run
python generate_desert_images.py
```

### For Free (Local):
```bash
# One-time setup
git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui
cd stable-diffusion-webui

# Download pixel art model (choose one)
# PixelArt Diffusion XL: https://civitai.com/models/120096/pixel-art-diffusion-xl
# Place .safetensors file in: models/Stable-diffusion/

# Start server
./webui.sh --api

# In another terminal, use the generation script
python generate_with_local_sd.py
```

---

## Complete Automation Script (Replicate)

Save this as `generate_all_desert_images.sh`:

```bash
#!/bin/bash

# Requires: pip install replicate pillow
# Set: export REPLICATE_API_TOKEN='your-token'

python3 << 'PYTHON_SCRIPT'
import replicate
import requests
from PIL import Image
import io

def generate_and_resize(prompt, negative, filename_base):
    """Generate image and create all size variants"""

    print(f"Generating {filename_base}...")

    # Generate at large size
    output = replicate.run(
        "nerijs/pixel-art-xl:latest",
        input={
            "prompt": prompt,
            "negative_prompt": negative,
            "width": 1920,
            "height": 1080,
            "num_inference_steps": 30
        }
    )

    # Download
    url = output[0] if isinstance(output, list) else output
    img_data = requests.get(url).content
    img = Image.open(io.BytesIO(img_data))

    # Save all sizes
    sizes = {
        'large': (1920, 1080),
        'medium': (1280, 720),
        'small': (640, 360),
        'nano': (320, 180)
    }

    for size_name, (width, height) in sizes.items():
        resized = img.resize((width, height), Image.NEAREST)  # Nearest neighbor for pixel art
        output_file = f"{filename_base}-{size_name}.png"
        resized.save(output_file)
        print(f"  Saved: {output_file}")

# Prompts
negative_prompt = "blurry, 3d, realistic, photograph, complex, busy, high detail"

# Background Light
generate_and_resize(
    "pixel art desert landscape, side-scrolling game background, bright sunny day, "
    "rolling sand dunes, distant rock formations, warm golden yellows, sandy oranges, "
    "blue sky, retro 16-bit gaming, clean pixels, horizontal view",
    negative_prompt,
    "background-light"
)

# Background Dark
generate_and_resize(
    "pixel art desert landscape, side-scrolling game background, night scene, "
    "rolling sand dunes, dark rock silhouettes, starry sky, deep purples, "
    "dark blues, retro 16-bit gaming, clean pixels, horizontal view",
    negative_prompt,
    "background-dark"
)

# Foreground Light
generate_and_resize(
    "pixel art desert foreground, saguaro cacti, palm trees, small rocks, "
    "scattered plants, green and brown, isolated elements, transparent background, "
    "retro 16-bit game sprites, clean pixels",
    negative_prompt + ", background, sky, connected elements",
    "foreground-light"
)

# Foreground Dark
generate_and_resize(
    "pixel art desert foreground at night, dark cacti, palm tree silhouettes, "
    "rocks, dark greens, dark browns, isolated elements, transparent background, "
    "retro 16-bit game sprites, clean pixels",
    negative_prompt + ", background, sky, bright colors, connected elements",
    "foreground-dark"
)

print("\n✓ All images generated!")
print("Note: You may need to manually remove backgrounds from foreground images in Piskel")
PYTHON_SCRIPT
```

Make executable and run:
```bash
chmod +x generate_all_desert_images.sh
./generate_all_desert_images.sh
```

This will create all 16 required PNG files automatically!

---

## Cost Comparison

| Service | Cost per image | Total (4 images) | Setup Difficulty |
|---------|---------------|------------------|------------------|
| **Replicate (SDXL)** | $0.0025 | **$0.01** | Easy |
| **Replicate (Pixel Art XL)** | $0.01 | **$0.04** | Easy |
| **OpenAI DALL-E 3** | $0.04 | **$0.16** | Easy |
| **Stable Diffusion (Local)** | Free | **Free** | Medium |

---

## Quick Start (Recommended)

```bash
# 1. Install
pip install replicate pillow requests

# 2. Get API token from https://replicate.com/account/api-tokens

# 3. Set token
export REPLICATE_API_TOKEN='r8_...'

# 4. Navigate to desert folder
cd media/backgrounds/desert/

# 5. Run the complete script above
# (Copy the generate_all_desert_images.sh content and save it)
./generate_all_desert_images.sh

# 6. Done! All 16 images created
```

Total cost: ~$0.04 and about 5 minutes of generation time.
