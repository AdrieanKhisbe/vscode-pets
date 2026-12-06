# Deep Dive: Image and Background Handling System

## Overview

VS Code Pets uses a sophisticated multi-layer image system for themes with dynamic loading based on theme, color mode, and pet size.

## Architecture

### Theme System (`src/panel/themes.ts`)

**Core Interface:**
```typescript
interface AbstractThemeInfo {
    name: string;
    description: string;
    effect?: Effect;  // Optional visual effect (snow, stars, leaves)

    floor(size: PetSize): number;  // Where pets stand
    backgroundImageUrl(basePetUri, themeKind, petSize): string;
    foregroundImageUrl(basePetUri, themeKind, petSize): string;
}
```

**Available Themes:**
- `none` - No theme
- `forest` - Forest scene with StarEffect
- `castle` - Castle scene
- `beach` - Beach scene with StarEffect
- `winter` - Winter scene with SnowEffect
- `autumn` - Autumn scene with LeafEffect

### Image URL Pattern

**Background:**
```
{basePetUri}/backgrounds/{themeName}/background-{light|dark}-{size}.png
```

**Foreground:**
```
{basePetUri}/backgrounds/{themeName}/foreground-{light|dark}-{size}.png
```

**Variables:**
- `basePetUri`: Webview URI to media folder (e.g., `vscode-webview://[id]/media`)
- `themeName`: One of forest, castle, beach, winter, autumn, desert
- `light|dark`: Derived from VS Code's `ColorThemeKind`
  - `ColorThemeKind.light` or `highContrastLight` → `light`
  - `ColorThemeKind.dark` or `highContrast` → `dark`
- `size`: One of `nano`, `small`, `medium`, `large`

**Example URLs:**
```
vscode-webview://abc123/media/backgrounds/forest/background-dark-medium.png
vscode-webview://abc123/media/backgrounds/winter/foreground-light-nano.png
```

### Floor Levels

Each theme defines floor levels (Y-coordinate) for each pet size. This determines where pets "stand" on the background.

**Forest Theme:**
```typescript
floor(size) {
    nano: 23px
    small: 30px
    medium: 40px
    large: 65px
}
```

**Castle/Beach Theme:**
```typescript
floor(size) {
    nano: 45px
    small: 60px
    medium: 80px
    large: 120px
}
```

**Winter Theme:**
```typescript
floor(size) {
    nano: 18px
    small: 20px
    medium: 30px
    large: 45px
}
```

**Autumn Theme:**
```typescript
floor(size) {
    nano: 7px
    small: 9px
    medium: 15px
    large: 20px
}
```

**Desert Theme:**
```typescript
floor(size) {
    nano: 45px
    small: 60px
    medium: 80px
    large: 120px
}
```

## Application Flow (`src/panel/main.ts`)

### Initialization

1. **Entry Point:** `petPanelApp()` called from extension host (extension.ts:1017)

```typescript
petPanelApp(
    basePetUri,      // Webview media URI
    theme,           // Theme enum value
    themeKind,       // VS Code color theme kind
    petColor,
    petSize,
    petType,
    throwBallWithMouse,
    disableEffects
)
```

2. **Theme Lookup:**
```typescript
const themeInfo = THEMES[theme];  // Get theme config
```

3. **Apply Backgrounds:**
```typescript
backgroundEl.style.backgroundImage = themeInfo.backgroundImageUrl(
    basePetUri,
    themeKind,
    petSize
);

foregroundEl.style.backgroundImage = themeInfo.foregroundImageUrl(
    basePetUri,
    themeKind,
    petSize
);
```

4. **Calculate Floor:**
```typescript
const floor = themeInfo.floor(petSize);
```

5. **Initialize Effects (if theme has them):**
```typescript
if (themeInfo.effect) {
    themeInfo.effect.init(
        foregroundCanvas,
        backgroundCanvas,
        petSize,
        floor,
        themeKind
    );
    if (!disableEffects) {
        themeInfo.effect.enable();
    }
}
```

### Layer Structure

**HTML Structure:**
```html
<div id="petCanvasContainer">
    <canvas id="ballCanvas"></canvas>           <!-- Ball physics -->
    <canvas id="foregroundEffectCanvas"></canvas>  <!-- Foreground effects (snow/leaves in front) -->
    <canvas id="backgroundEffectCanvas"></canvas>  <!-- Background effects (stars behind) -->
</div>
<div id="petsContainer"></div>  <!-- Pet sprites -->
<div id="foreground"></div>     <!-- Foreground image layer -->
<div id="background"></div>     <!-- Background image layer -->
```

**Rendering Order (bottom to top):**
1. `#background` - Background image (trees, sky, etc.)
2. `#backgroundEffectCanvas` - Background effects (stars)
3. Pet sprites - Animated pet images
4. `#ballCanvas` - Ball physics
5. `#foregroundEffectCanvas` - Foreground effects (falling snow/leaves)
6. `#foreground` - Foreground image (grass, decorations)

## Pet Image Loading

**Pet Sprite Pattern:**
```
{basePetUri}/{petType}/{petColor}/{animation}-{frame}.gif
```

**Example:**
```
vscode-webview://abc123/media/cat/brown/walk_0.gif
vscode-webview://abc123/media/dog/black/idle_1.gif
```

### Pet Icon Pattern

**Color-Specific Icon:**
```
media/{petType}/icon_{color}.png
```

**Default Icon:**
```
media/{petType}/icon.png
```

**Ultimate Fallback:**
```
media/cat.svg
```

**Resolution Logic (extension.ts:524-552):**
1. Try `icon_{color}.png` (e.g., `media/dog/icon_brown.png`)
2. If not exists, try `icon.png` (e.g., `media/dog/icon.png`)
3. If not exists, use fallback `media/cat.svg`

## Media Asset Structure

```
media/
├── backgrounds/
│   ├── autumn/
│   │   ├── background-dark-nano.png
│   │   ├── background-dark-small.png
│   │   ├── background-dark-medium.png
│   │   ├── background-dark-large.png
│   │   ├── background-light-nano.png
│   │   ├── background-light-small.png
│   │   ├── background-light-medium.png
│   │   ├── background-light-large.png
│   │   ├── foreground-dark-nano.png
│   │   ├── foreground-dark-small.png
│   │   ├── foreground-dark-medium.png
│   │   ├── foreground-dark-large.png
│   │   ├── foreground-light-nano.png
│   │   ├── foreground-light-small.png
│   │   ├── foreground-light-medium.png
│   │   └── foreground-light-large.png
│   ├── beach/         [same structure]
│   ├── castle/        [same structure]
│   ├── forest/        [same structure]
│   ├── winter/        [same structure]
│   └── desert/        [same structure - CUSTOM ADDITION]
├── cat/
│   ├── brown/         (animated GIFs)
│   ├── black/
│   ├── ...
│   └── icon.png
├── dog/
│   ├── brown/
│   ├── ...
│   └── icon.png
└── [24 pet types total]
```

**Required Files per Theme:**
- 8 background images (4 sizes × 2 color modes)
- 8 foreground images (4 sizes × 2 color modes)
- **Total: 16 PNG files per theme**

**Current Themes:** 6 themes × 16 files = **96 background/foreground images**

## Visual Effects System

Located in `src/panel/effects/`

### Effect Types

1. **SnowEffect** (`effects/snow.ts`)
   - Used by: Winter theme
   - Renders falling snowflakes
   - Two layers: foreground (in front of pets) + background (behind pets)

2. **StarEffect** (`effects/stars.ts`)
   - Used by: Forest, Beach themes
   - Renders twinkling stars
   - Background layer only

3. **LeafEffect** (`effects/leaves.ts`)
   - Used by: Autumn theme
   - Renders falling autumn leaves
   - Two layers

### Effect Interface

```typescript
interface Effect {
    init(
        foregroundCanvas: HTMLCanvasElement,
        backgroundCanvas: HTMLCanvasElement,
        petSize: PetSize,
        floor: number,
        themeKind: ColorThemeKind
    ): void;

    enable(): void;
    disable(): void;
    handleResize(): void;
}
```

## Configuration Changes

When user changes theme settings, the extension reloads:

**Trigger:** `vscode.workspace.onDidChangeConfiguration` (extension.ts:684-721)

**Affected Settings:**
- `vscode-pets.petColor`
- `vscode-pets.petType`
- `vscode-pets.petSize`
- `vscode-pets.theme`
- `workbench.colorTheme` (VS Code's theme)

**Handler:**
```typescript
panel.updateTheme(getConfiguredTheme(), getConfiguredThemeKind());
panel.update();  // Regenerates HTML with new image URLs
```

## Adding a New Theme

To add a new theme (like "desert"):

### 1. Add Theme Enum Value

**File:** `src/common/types.ts`
```typescript
export const enum Theme {
    none = 'none',
    forest = 'forest',
    castle = 'castle',
    beach = 'beach',
    winter = 'winter',
    autumn = 'autumn',
    desert = 'desert',  // ✅ Added
}
```

### 2. Create Theme Class

**File:** `src/panel/themes.ts`
```typescript
class DesertThemeInfo extends ThemeInfo {
    name = 'desert';
    description = 'A desert theme';
    effect = undefined;  // Or add custom effect

    floor(size: PetSize): number {
        switch (size) {
            case PetSize.small: return 60;
            case PetSize.medium: return 80;
            case PetSize.large: return 120;
            case PetSize.nano:
            default: return 45;
        }
    }
}
```

### 3. Register Theme

**File:** `src/panel/themes.ts`
```typescript
export const THEMES: Record<Theme, ThemeInfo> = {
    // ...existing themes...
    desert: new DesertThemeInfo(),
};
```

### 4. Add Theme to Configuration

**File:** `package.json`
```json
{
    "vscode-pets.theme": {
        "type": "string",
        "enum": ["none", "forest", "castle", "beach", "winter", "autumn", "desert"],
        "default": "none",
        "enumItemLabels": [
            "None",
            "Forest",
            "Castle",
            "Beach",
            "Winter",
            "Autumn",
            "Desert"  // ✅ Added
        ]
    }
}
```

### 5. Create Media Assets

**Required files in** `media/backgrounds/desert/`:
```
background-dark-nano.png
background-dark-small.png
background-dark-medium.png
background-dark-large.png
background-light-nano.png
background-light-small.png
background-light-medium.png
background-light-large.png
foreground-dark-nano.png
foreground-dark-small.png
foreground-dark-medium.png
foreground-dark-large.png
foreground-light-nano.png
foreground-light-small.png
foreground-light-medium.png
foreground-light-large.png
```

**Image Specifications:**
- Format: PNG with transparency
- Background: Scenery, sky, distant objects
- Foreground: Ground, grass, near objects (pets walk "under" this)
- Sizes: Adjust dimensions to match pet size multipliers
- Color modes: Dark mode should work well with dark VS Code themes

## Security Considerations

**Content Security Policy:**
- Images loaded from webview URI only
- `img-src` limited to webview.cspSource + https
- Nonce-based script loading
- LocalResourceRoots restricted to `/media`

**Asset Loading:**
- All assets served through VS Code's webview protocol
- No external image loading
- Sandboxed execution context

## Performance

**Image Loading:**
- Background images loaded on theme change
- Cached by browser between sessions
- Total size: ~96 background PNGs + pet sprite GIFs

**Effect Rendering:**
- Canvas-based rendering at 60 FPS
- Paused when webview not visible
- Resize handler re-initializes canvases

**Optimization Tips:**
- Compress PNGs (keep transparency)
- Use appropriate dimensions for each size
- Minimize foreground transparency overlap
- Consider lazy-loading pet sprites
