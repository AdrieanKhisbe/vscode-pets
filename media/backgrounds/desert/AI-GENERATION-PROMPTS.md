# Desert Theme - Enhanced AI Generation Prompts

## Strategy Overview

Generate images using AI (Midjourney, DALL-E, or Stable Diffusion), then refine in Piskel.

### Recommended Workflow:
1. Generate at 1920x1080 using prompts below
2. Download and open in Piskel (File > Import)
3. Apply pixel art effect (resize down then up using nearest-neighbor)
4. Clean up and adjust colors
5. Create smaller sizes by scaling down

---

## Background Images

### Background - Light Mode (Sunny Desert Day)

**For Midjourney v6:**
```
pixel art desert landscape, side-scrolling game background, bright midday sun,
rolling sand dunes with texture, distant rock formations and mesas,
saguaro cacti silhouettes far in background, warm color palette,
golden yellows #FFD966, sandy oranges #E69A5C, tan browns #C49A6C,
clear blue sky #87CEEB gradient to #B0E0E6, retro gaming style,
2D platformer aesthetic, clean pixel art, 16:9 aspect ratio --ar 16:9 --style raw --v 6
```

**For DALL-E 3:**
```
Create a pixel art desert landscape background for a 2D side-scrolling game.
Style: retro 16-bit gaming aesthetic, clean pixel art. Scene: bright sunny desert day
with rolling sand dunes in the foreground, distant rock formations and mesas on the
horizon. Color palette: warm golden yellows, sandy oranges, tan browns for the sand,
clear blue sky. Simple composition, game background style, 1920x1080 resolution,
side view perspective.
```

**For Stable Diffusion (with pixel art model):**
```
pixel art, 16-bit style, desert landscape background, game environment,
side scrolling view, sand dunes, distant mesas, blue sky, warm colors,
golden sand, retro gaming, clean pixels, horizontal composition,
masterpiece, high quality
Negative prompt: blurry, 3D, realistic, photograph, complex, busy
```

---

### Background - Dark Mode (Desert Twilight/Night)

**For Midjourney v6:**
```
pixel art desert landscape, side-scrolling game background, twilight desert night,
rolling sand dunes with shadows, distant rock formations silhouettes,
starry night sky with Milky Way, cool color palette, deep purples #4A3F5C,
dark blues #2C3E50, navy sky #1A1A2E gradient to #16213E,
sand in moonlight with purple-blue tones #5C4F66, sparse stars,
retro gaming style, 2D platformer aesthetic, clean pixel art,
16:9 aspect ratio --ar 16:9 --style raw --v 6
```

**For DALL-E 3:**
```
Create a pixel art desert landscape background for a 2D side-scrolling game at night.
Style: retro 16-bit gaming aesthetic, clean pixel art. Scene: twilight/night desert
with rolling sand dunes, distant rock formation silhouettes against a starry sky.
Color palette: deep purples, dark blues, navy for the sky, sand shown in cool
blue-purple moonlight tones. Stars visible in sky. Atmospheric, moody, simple
composition, game background style, 1920x1080 resolution, side view perspective.
```

**For Stable Diffusion:**
```
pixel art, 16-bit style, desert landscape at night, game environment background,
side scrolling view, sand dunes, dark silhouettes of mesas, starry sky,
cool purple and blue tones, moonlit sand, retro gaming, clean pixels,
horizontal composition, atmospheric, masterpiece, high quality
Negative prompt: blurry, 3D, realistic, photograph, sun, daytime, busy
```

---

## Foreground Images

### Foreground - Light Mode (Desert Vegetation)

**For Midjourney v6:**
```
pixel art desert foreground elements, transparent background, game sprites,
saguaro cacti, prickly pear cacti, barrel cactus, small palm trees,
desert grass tufts, rocks, isolated plants scattered composition,
warm color palette, green cacti #6B8E23 and #8FBC8F, brown palm trunks #8B7355,
tan rocks #D2B48C, retro 16-bit gaming style, clean pixel art,
no background, PNG transparent, 16:9 layout --ar 16:9 --style raw --v 6
```

**For DALL-E 3:**
```
Create pixel art desert foreground elements for a 2D game on a transparent background.
Style: retro 16-bit gaming aesthetic, clean pixel art. Elements: saguaro cacti,
prickly pear cacti, small palm trees, desert grass, small rocks, scattered across
the canvas. Colors: green cacti with highlights, brown palm tree trunks, tan rocks.
Elements should be isolated (not touching) like game sprites. Transparent background,
1920x1080 layout, elements arranged across bottom third of canvas.
```

**For Stable Diffusion:**
```
pixel art, 16-bit style, desert plants and cacti, game sprites, saguaro cactus,
palm trees, rocks, foreground elements, green and brown tones, scattered composition,
clean pixels, transparent background, retro gaming, isolated elements,
masterpiece, high quality, alpha channel
Negative prompt: background, sky, sand, connected elements, blurry, realistic
```

**Note:** If AI doesn't generate true transparency, you'll need to remove the background in Piskel:
1. Import image to Piskel
2. Use Paint Bucket tool to select background color
3. Delete background color to make transparent

---

### Foreground - Dark Mode (Night Vegetation)

**For Midjourney v6:**
```
pixel art desert foreground elements at night, transparent background, game sprites,
dark silhouettes of saguaro cacti, prickly pear cacti, palm trees,
desert grass tufts, rocks, isolated plants scattered composition,
dark color palette, deep green cacti #3A5F3B and #4A6F4A, dark brown #3D2817,
cool gray rocks #6B6B6B, subtle blue moonlight tint, retro 16-bit gaming style,
clean pixel art, no background, PNG transparent, 16:9 layout --ar 16:9 --style raw --v 6
```

**For DALL-E 3:**
```
Create pixel art desert foreground elements for a 2D game at night on transparent background.
Style: retro 16-bit gaming aesthetic, clean pixel art. Elements: darker silhouettes of
saguaro cacti, prickly pear cacti, palm trees, desert grass, rocks, scattered across canvas.
Colors: deep dark greens for cacti, very dark browns for palm trunks, cool gray rocks,
subtle blue moonlight highlights. Elements should be isolated like game sprites.
Transparent background, 1920x1080 layout, elements in bottom third.
```

**For Stable Diffusion:**
```
pixel art, 16-bit style, desert plants at night, dark cacti silhouettes, palm trees,
rocks, foreground elements, dark green and brown tones, moonlight highlights,
scattered composition, clean pixels, transparent background, retro gaming,
isolated elements, masterpiece, high quality, alpha channel
Negative prompt: bright colors, background, sky, daytime, connected, blurry, realistic
```

---

## Color Palette Reference

### Light Mode Colors
```
Sky Top: #87CEEB (light blue)
Sky Bottom: #B0E0E6 (powder blue)
Sand Highlights: #FFD966 (golden yellow)
Sand Base: #E69A5C (sandy orange)
Sand Shadows: #C49A6C (tan brown)
Rock Formations: #A0826D (dusty brown)
Cacti: #6B8E23 (olive green) + #8FBC8F (light green)
Palm Trunks: #8B7355 (tan brown)
```

### Dark Mode Colors
```
Sky Top: #1A1A2E (very dark blue)
Sky Middle: #16213E (navy)
Sky Bottom: #2C3E50 (dark blue-gray)
Sand Base: #5C4F66 (purple-gray)
Sand Shadows: #4A3F5C (deep purple)
Rock Silhouettes: #2D2438 (very dark purple)
Cacti: #3A5F3B (dark olive) + #4A6F4A (dark green)
Palm Trunks: #3D2817 (very dark brown)
Stars: #FFFFFF (white) at low opacity
```

---

## Post-Generation Processing in Piskel

### Step 1: Import to Piskel
1. Go to https://www.piskelapp.com/
2. Click "Create Sprite"
3. Set size to 1920x1080
4. File > Import > select your AI-generated image

### Step 2: Pixelate Effect
1. Go to Edit > Resize
2. Resize down to 480x270 (quarter size) - nearest neighbor
3. Then resize back up to 1920x1080 - nearest neighbor
4. This creates the pixel art effect

### Step 3: Color Adjustment
1. Use "Posterize" or reduce color palette
2. Manually adjust colors using the palette above
3. Clean up any artifacts with pencil tool

### Step 4: Create Transparency (Foreground Only)
1. Select paint bucket tool
2. Click background areas
3. Press Delete to make transparent
4. Clean edges with eraser

### Step 5: Export Sizes
Create each size (use nearest neighbor scaling):
- Large: 1920x1080 (current)
- Medium: 1280x720 (Edit > Resize)
- Small: 640x360
- Nano: 320x180

Save each as:
- `background-light-large.png`
- `background-light-medium.png`
- etc.

---

## Alternative: ComfyUI Workflow

If you want more control, use ComfyUI with this workflow:
1. Use SD 1.5 with pixel art checkpoint
2. Generate at 512x512
3. Upscale 4x with nearest neighbor
4. Apply pixel art filter
5. Final resize to target dimensions

---

## Testing Your Images

After creating the images:
1. Place them in `media/backgrounds/desert/`
2. Rebuild the extension
3. Open vscode-pets
4. Select "Desert" theme from settings
5. Check if pets are positioned correctly on the ground
6. Adjust floor values in `src/panel/themes.ts` if needed

---

## Quick Checklist

- [ ] Generate background-light (sunny day)
- [ ] Generate background-dark (twilight/night)
- [ ] Generate foreground-light (daytime vegetation)
- [ ] Generate foreground-dark (nighttime vegetation)
- [ ] Process each in Piskel (pixelate, adjust colors)
- [ ] Remove backgrounds from foreground images
- [ ] Create all 4 size variants (nano, small, medium, large)
- [ ] Total: 16 PNG files
- [ ] Test in vscode-pets
