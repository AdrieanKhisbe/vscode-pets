# VS Code Pets - Project Overview

## Project Information

**Name:** vscode-pets-and-co
**Type:** VS Code Extension (TypeScript)
**Repository:** Monolith
**Primary Language:** TypeScript
**Architecture:** Dual-Process Extension with Webview

## Quick Reference

### Technology Stack

| Component | Technology |
|-----------|-----------|
| Platform | VS Code Extension API ^1.73.0 |
| Language | TypeScript 4.7.4 |
| Build Tool | Webpack 5.95.0 |
| UI | Webview API (HTML/CSS/Canvas) |
| Testing | Mocha 10.8.2 + Chai 5.1.2 |
| Localization | @vscode/l10n 0.0.10 |

### Project Structure

```
vscode-pets/
├── src/
│   ├── common/          Core types and utilities
│   ├── extension/       Extension host (Node.js)
│   ├── panel/           Webview UI (Browser)
│   │   ├── effects/     Visual effects (snow, stars, leaves)
│   │   └── pets/        Pet implementations (24 types)
│   └── test/            Test suite
├── media/
│   ├── backgrounds/     Theme assets (6 themes × 16 images)
│   ├── [petType]/       Pet sprites and icons (24 pets)
│   └── *.css, fonts     Styles and assets
├── docs/                📍 Documentation (you are here)
├── l10n/                Localization files
└── out/, dist/          Compiled outputs
```

### Entry Points

| Mode | Entry Point | Output |
|------|-------------|--------|
| Extension Host | `src/extension/extension.ts` | `out/extension/extension.js` |
| Webview Panel | `src/panel/main.ts` | `media/main-bundle.js` |
| Web Extension | `src/extension/extension.ts` | `dist/web/extension-web.js` |

## Architecture Overview

### Dual-Process Design

**Extension Host (Node.js):**
- Registers commands and views
- Manages configuration and state
- Controls webview lifecycle
- Persists pet collection

**Webview (Browser):**
- Renders pets with animations
- Applies theme backgrounds
- Handles visual effects
- Manages ball physics

**Communication:** postMessage protocol

### Key Features

- **24 Pet Types:** cat, dog, snake, clippy, totoro, and more
- **6 Themes:** forest, castle, beach, winter, autumn, desert
- **Visual Effects:** Snow, stars, falling leaves
- **Pet Behaviors:** Walking, sitting, chasing, friendship
- **Customization:** Colors, sizes, names
- **State Persistence:** Pets saved across sessions
- **Localization:** Multi-language support

## Core Components

### 1. Type System (`src/common/types.ts`)

Defines core enums and data structures:
- `PetType` - 24 pet variants
- `PetColor` - 20+ color options
- `PetSize` - nano, small, medium, large
- `Theme` - 6 background themes
- `ColorThemeKind` - VS Code theme modes

### 2. Extension Host (`src/extension/extension.ts`)

1,300 lines managing:
- Command registration (9 commands)
- Webview panel and view providers
- Configuration handling
- State persistence (GlobalState)
- Pet import/export

### 3. Webview UI (`src/panel/main.ts`)

Entry point for webview rendering:
- Theme application
- Pet spawning and management
- Animation tick system (100ms interval)
- Message handling from extension

### 4. Theme System (`src/panel/themes.ts`)

Multi-layer background system:
- Background + Foreground images
- Light/Dark mode support
- 4 size variants per theme
- Floor level calculations
- Visual effects integration

### 5. Pet Factory (`src/panel/pets.ts`)

Creates and manages pet instances:
- Pet type validation
- Color availability checking
- Pet collection management
- Friend relationships

## Development

### Build Commands

```bash
npm run compile        # Build all
npm run watch          # Watch mode
npm test               # Run tests
npm run lint           # Check code quality
npm run lint:fix       # Auto-fix issues
```

### Project Scripts

| Script | Purpose |
|--------|---------|
| `compile:panel` | Webpack bundle webview |
| `compile:extension` | TypeScript compile extension |
| `compile:web` | Webpack web extension |
| `compile:test` | TypeScript compile tests |
| `test:web` | Test web extension |
| `test:coverage` | Run with coverage |

## Asset Management

### Theme Assets

**Location:** `media/backgrounds/{theme}/`

**Requirements per theme:**
- 8 background PNGs (4 sizes × 2 modes)
- 8 foreground PNGs (4 sizes × 2 modes)

**Naming pattern:**
```
background-{light|dark}-{nano|small|medium|large}.png
foreground-{light|dark}-{nano|small|medium|large}.png
```

### Pet Assets

**Location:** `media/{petType}/{color}/`

**Files:**
- Animation GIFs: `{action}_{frame}.gif`
- Icon: `icon.png` or `icon_{color}.png`

**Total:** 24 pet types with multiple color variants

## Configuration

### Extension Settings

| Setting | Type | Default | Description |
|---------|------|---------|-------------|
| `vscode-pets.petType` | enum | `cat` | Default pet type |
| `vscode-pets.petColor` | enum | `brown` | Default color |
| `vscode-pets.petSize` | enum | `nano` | Pet size |
| `vscode-pets.theme` | enum | `none` | Background theme |
| `vscode-pets.position` | enum | `explorer` | Panel or explorer |
| `vscode-pets.throwBallWithMouse` | boolean | `false` | Mouse throwing |
| `vscode-pets.disableEffects` | boolean | `false` | Disable effects |

## State Management

### GlobalState (Synced)

- `vscode-pets.extra-pets.types` - Pet types array
- `vscode-pets.extra-pets.colors` - Pet colors array
- `vscode-pets.extra-pets.names` - Pet names array

### Webview State

- Pet positions and states
- Current behaviors
- Friend relationships

## Testing

### Test Structure

- **Unit Tests:** `src/test/suite/`
- **Framework:** Mocha + Chai
- **DOM Testing:** JSDOM
- **Coverage:** NYC

### Running Tests

```bash
npm test                  # Desktop tests
npm run test:web          # Web extension tests
npm run test:coverage     # With coverage report
```

## Localization

**System:** `@vscode/l10n`
**Location:** `l10n/` directory
**Supported:** Multiple languages via translation files

## Performance

### Resource Usage

- Extension: ~5MB RAM
- Webview: ~20-50MB (varies with pet count)
- Assets: ~10MB total

### Optimization

- Tick only when visible
- Effects can be disabled
- State saved on changes only
- Canvas resize throttled

## Security

### Content Security Policy

- Scripts: Nonce-based only
- Images: Webview URI + HTTPS
- No eval, no inline scripts
- LocalResourceRoots: `/media` only

## License

MIT License

## Repository

https://github.com/tonybaloney/vscode-pets

## Marketplace

https://marketplace.visualstudio.com/items?itemName=tonybaloney.vscode-pets
