# Desert Theme Assets

This directory contains the background and foreground images for the desert theme.

## Required Files

### Background Images (8 files)
- `background-light-nano.png` - 320x180px
- `background-light-small.png` - 640x360px
- `background-light-medium.png` - 1280x720px
- `background-light-large.png` - 1920x1080px
- `background-dark-nano.png` - 320x180px
- `background-dark-small.png` - 640x360px
- `background-dark-medium.png` - 1280x720px
- `background-dark-large.png` - 1920x1080px

### Foreground Images (8 files)
- `foreground-light-nano.png` - 320x180px
- `foreground-light-small.png` - 640x360px
- `foreground-light-medium.png` - 1280x720px
- `foreground-light-large.png` - 1920x1080px
- `foreground-dark-nano.png` - 320x180px
- `foreground-dark-small.png` - 640x360px
- `foreground-dark-medium.png` - 1280x720px
- `foreground-dark-large.png` - 1920x1080px

## Design Specifications

### Theme Concept
- **Visual Elements:** Sand dunes, cacti, rock formations, oasis elements (palm trees)
- **Color Palette:** Mixed warm and cool tones
  - Light mode: Bright sunny desert (warm yellows, oranges, tan, sandy beige)
  - Dark mode: Twilight/night desert (deep blues, purples, cooler tones, stars)
- **Style:** Pixel art matching existing vscode-pets themes
- **Layers:** Background layer (sky, distant mesas/rocks, dunes), Foreground layer (cacti, vegetation)

### Inspiration
Reference image: https://files.idyllic.app/files/static/3115098?width=640&optimizer=image

### Example Existing Themes
Look at `autumn`, `beach`, and `forest` directories for style reference.

## Image Generation Tools

### Option 1: Pixel Art Software (Recommended)
1. **Aseprite** (paid, ~$20) - Professional pixel art tool
2. **Piskel** (free, web-based) - https://www.piskelapp.com/
3. **LibreSprite** (free) - Open-source Aseprite fork

### Option 2: AI Generation + Manual Refinement

#### AI Prompts for Midjourney/DALL-E/Stable Diffusion:

**Light Mode Background:**
```
pixel art desert landscape background, bright sunny day, sand dunes in foreground,
rock formations and mesas in distance, warm golden yellows and orange tones,
blue sky, game environment background style, 2D side view, --ar 16:9
```

**Dark Mode Background:**
```
pixel art desert landscape background, twilight night scene, sand dunes in foreground,
dark silhouettes of rock formations and mesas in distance, deep purple and blue tones,
starry sky, game environment background style, 2D side view, --ar 16:9
```

**Light Mode Foreground:**
```
pixel art desert foreground elements, saguaro cacti, prickly pear cacti,
small palm trees, desert grass tufts, transparent background,
warm tan and green tones, game sprite style, 2D side view, isolated elements
```

**Dark Mode Foreground:**
```
pixel art desert foreground elements at night, dark silhouettes of cacti and palm trees,
darker green and brown tones, transparent background, game sprite style,
2D side view, isolated elements
```

#### Post-Processing Steps:
1. Generate at large size (1920x1080)
2. Use pixel art filter or downscale in steps
3. Apply posterization to reduce colors
4. Clean up artifacts manually in pixel art software
5. Create smaller sizes by downscaling with nearest-neighbor algorithm

### Option 3: Commission an Artist
Find pixel artists on:
- Fiverr
- r/PixelArt
- itch.io forums
- Twitter (#pixelart)

Budget: ~$50-150 for full set

## Creation Workflow

1. **Start with Large Size:** Create 1920x1080 versions first
2. **Separate Layers:**
   - Background: Sky, distant elements, dunes
   - Foreground: Cacti, vegetation (needs transparency)
3. **Create Both Themes:**
   - Light mode first
   - Dark mode by adjusting colors/lighting
4. **Downscale:** Use nearest-neighbor scaling to create smaller sizes
5. **Test:** Load in vscode-pets and verify positioning/appearance

## Floor Height Reference
The floor values in `DesertThemeInfo` are set to match the beach theme (sandy ground):
- nano: 45px
- small: 60px
- medium: 80px
- large: 120px

Adjust these if pets appear to float or sink into the ground.
