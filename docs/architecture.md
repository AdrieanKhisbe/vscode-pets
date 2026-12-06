# VS Code Pets - Architecture Documentation

## Executive Summary

**Project:** vscode-pets-and-co
**Type:** VS Code Extension (TypeScript)
**Architecture:** Dual-Process with Webview Communication
**Primary Purpose:** Interactive pet companion extension for VS Code

## Technology Stack

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| **Platform** | VS Code Extension API | ^1.73.0 | Extension host |
| **Language** | TypeScript | 4.7.4 | Type-safe development |
| **Build** | Webpack | 5.95.0 | Bundle extension + webview |
| **UI Framework** | Webview API | - | Custom HTML/CSS/Canvas rendering |
| **Testing** | Mocha + Chai | 10.8.2 / 5.1.2 | Unit & integration tests |
| **Linting** | ESLint + Prettier | - | Code quality |
| **Localization** | @vscode/l10n | 0.0.10 | Multi-language support |

## Architecture Pattern

### Dual-Process Architecture

```
┌─────────────────────────────────────┐
│   VS Code Extension Host (Node.js)  │
│                                      │
│  ┌────────────────────────────────┐ │
│  │   extension/extension.ts       │ │
│  │   - Command registration       │ │
│  │   - Configuration management   │ │
│  │   - State persistence          │ │
│  │   - Webview lifecycle          │ │
│  └──────────┬─────────────────────┘ │
│             │ postMessage()          │
│             ↓                        │
└─────────────┼─────────────────────┬──┘
              │                     │
    ┌─────────┼─────────────────────┼──────┐
    │         │  Webview (Browser)  │      │
    │  ┌──────┴──────────────────┐  │      │
    │  │  panel/main.ts          │  │      │
    │  │  - Pet rendering        │←─┤      │
    │  │  - Animation engine     │  │      │
    │  │  - Theme application    │  │      │
    │  │  - Effects (snow/stars) │  │      │
    │  └─────────────────────────┘  │      │
    │                                │      │
    │  ┌─────────────────────────┐  │      │
    │  │  Canvas Layers          │  │      │
    │  │  - Background           │  │      │
    │  │  - Pets                 │  │      │
    │  │  - Foreground           │  │      │
    │  │  - Effects              │  │      │
    │  └─────────────────────────┘  │      │
    └────────────────────────────────┴──────┘
```

### Web Extension Support

The extension supports **VS Code for Web** (vscode.dev, GitHub Codespaces):

```
┌──────────────────────────────────┐
│  Web Worker Context              │
│  - extension-web.js              │
│  - Limited Node.js APIs          │
│  - Polyfills (path-browserify)   │
└──────────────────────────────────┘
```

## Component Architecture

### 1. Extension Host (`src/extension/`)

**Responsibilities:**
- Register VS Code commands
- Manage webview panels and views
- Persist state (GlobalState/Memento)
- Handle configuration changes
- Coordinate between VS Code and webview

**Key Classes:**
- `PetPanel` - Manages panel webview
- `PetWebviewViewProvider` - Manages explorer view
- `PetSpecification` - Pet data model
- `PetWebviewContainer` - Shared webview logic

**State Management:**
- GlobalState keys: pet types, colors, names
- Synchronized across devices (Settings Sync enabled)
- Serialization/deserialization for panel restoration

### 2. Webview UI (`src/panel/`)

**Responsibilities:**
- Render pets with animations
- Apply theme backgrounds and effects
- Handle ball throwing physics
- Manage pet collection and behaviors
- Persist webview state

**Key Modules:**
- `main.ts` - Webview entry point
- `themes.ts` - Theme system
- `pets.ts` - Pet factory and collection
- `ball.ts` - Ball physics
- `states.ts` - State management
- `sequences.ts` - Animation sequences

**Rendering Architecture:**
```
HTML Elements:
├── #background (Theme background image)
├── #backgroundEffectCanvas (Stars/effects behind pets)
├── #petsContainer
│   ├── Pet sprites (IMG elements)
│   ├── Collision divs
│   └── Speech bubbles
├── #ballCanvas (Ball rendering)
├── #foregroundEffectCanvas (Snow/leaves in front)
└── #foreground (Theme foreground image)
```

### 3. Pet System (`src/panel/pets/`)

**Architecture:**
- Factory pattern for pet creation
- 24 pet types with unique behaviors
- State machine for animations
- Collision detection
- Social behaviors (friendship, chasing)

**Pet Types:**
- bunny, cat, chicken, clippy, cockatiel, crab
- deno, dog, fox, frog, horse, mod, morph
- panda, rat, rocky, rubber-duck, skeleton
- snail, snake, squirrel, totoro, turtle, zappy

### 4. Common Types (`src/common/`)

**Core Enums:**
- `PetType` - All pet variants
- `PetColor` - Color variations
- `PetSize` - nano, small, medium, large
- `Theme` - Background themes
- `ColorThemeKind` - VS Code theme mode

**Utilities:**
- `localize.ts` - i18n Quick Pick helpers
- `names.ts` - Random name generation

## Communication Protocol

### Extension → Webview

| Message | Purpose | Payload |
|---------|---------|---------|
| `spawn-pet` | Create pet | `{type, color, name}` |
| `delete-pet` | Remove pet | `{name, type, color}` |
| `throw-ball` | Throw ball | - |
| `tick` | Animation frame | - |
| `reset-pet` | Remove all | - |

### Webview → Extension

| Message | Purpose | Payload |
|---------|---------|---------|
| `alert` | Show error | `{text}` |
| `info` | Show info | `{text}` |
| `list-pets` | Return inventory | CSV list |

## Data Flow

### Pet Spawning Flow

```
User clicks "Spawn Pet"
    ↓
Extension: vscode-pets.spawn-pet command
    ↓
Show Quick Pick (pet type)
    ↓
Show Quick Pick (color) [if multiple]
    ↓
Show Input Box (name)
    ↓
Create PetSpecification
    ↓
Save to GlobalState
    ↓
postMessage({command: 'spawn-pet', ...})
    ↓
Webview: addPetToPanel()
    ↓
Create DOM elements (img, collision, bubble)
    ↓
Initialize pet behavior state machine
    ↓
Start animation loop
```

### Theme Change Flow

```
User changes theme setting
    ↓
onDidChangeConfiguration event
    ↓
panel.updateTheme(theme, themeKind)
    ↓
panel.update() - regenerate HTML
    ↓
Webview reloads with new background URLs
    ↓
Apply background images to DOM
    ↓
Initialize effects (snow/stars/leaves)
    ↓
Update floor level for pets
```

## Build Configuration

### Webpack Dual Configuration

**1. Desktop Panel Bundle:**
```javascript
{
  entry: './src/panel/main.ts',
  output: 'media/main-bundle.js',
  target: 'web',
  configFile: 'tsconfig.panel.json'
}
```

**2. Web Extension Bundle:**
```javascript
{
  entry: './src/extension/extension.ts',
  output: 'dist/web/extension-web.js',
  target: 'webworker',
  configFile: 'tsconfig.web.json',
  polyfills: ['path-browserify', 'process']
}
```

### TypeScript Configurations

- `tsconfig.extension.json` - Extension host
- `tsconfig.panel.json` - Webview panel
- `tsconfig.test.json` - Test files
- `tsconfig.web.json` - Web extension
- `tsconfig.json` - Base config

## Asset Management

### Media Directory Structure

```
media/
├── backgrounds/        Theme backgrounds (96 PNGs)
├── [petType]/         Pet sprites and icons
├── reset.css          CSS reset
├── pets.css           Pet styles
├── Silkscreen-Regular.ttf  Font
└── cat.svg            Fallback icon
```

### Asset Loading Strategy

**Background Images:**
- Pattern: `backgrounds/{theme}/background-{light|dark}-{size}.png`
- Loaded via CSS background-image
- Responsive to VS Code theme changes

**Pet Sprites:**
- Pattern: `{petType}/{color}/{animation}_{frame}.gif`
- Loaded as IMG elements
- Animated via state machine

**Icons:**
- Hierarchy: `{petType}/icon_{color}.png` → `{petType}/icon.png` → `cat.svg`
- Used in Quick Pick UI

## State Persistence

### Extension State (GlobalState)

**Keys:**
- `vscode-pets.extra-pets.types: PetType[]`
- `vscode-pets.extra-pets.colors: PetColor[]`
- `vscode-pets.extra-pets.names: string[]`

**Synchronized:** Yes (Settings Sync)

### Webview State

**Stored:**
```typescript
{
  petStates: [{
    petName, petColor, petType,
    petState, petFriend,
    elLeft, elBottom
  }],
  petCounter: number
}
```

**Persistence:** VS Code Webview State API

## Extension Points

### VS Code Contributions

**Commands:**
- `vscode-pets.start` - Start pet session
- `vscode-pets.spawn-pet` - Add pet
- `vscode-pets.delete-pet` - Remove pet
- `vscode-pets.throw-ball` - Throw ball
- `vscode-pets.roll-call` - List pets
- Import/export pet lists

**Views:**
- `petsView` - Explorer sidebar webview
- `petCoding` - Panel webview

**Configuration:**
- Pet type, color, size
- Theme selection
- Position (panel/explorer)
- Effects toggle
- Mouse throwing toggle

### Activation Events

- `onCommand:vscode-pets.*`
- `onWebviewPanel:petCoding`
- `onView:petsView`
- `onStartupFinished`

## Performance Characteristics

### Resource Usage

**Memory:**
- Extension host: Minimal (~5MB)
- Webview: Moderate (~20-50MB with multiple pets)
- Assets: ~10MB (all themes + pets)

**CPU:**
- Tick interval: 100ms
- Animation rendering: Canvas-based
- Only active when webview visible

**Network:**
- Zero external requests
- All assets local

### Optimization Strategies

- Webview only ticks when visible
- Effects disabled option
- Lazy pet creation
- State serialization on change
- Canvas resize throttling

## Security Model

### Content Security Policy

```
default-src 'none';
style-src ${webview.cspSource} 'nonce-${nonce}';
img-src ${webview.cspSource} https:;
script-src 'nonce-${nonce}';
font-src ${webview.cspSource};
```

**Restrictions:**
- No eval
- No inline scripts (nonce required)
- Images from webview URI only
- LocalResourceRoots: `/media` only

### Sandboxing

- Webview runs in isolated context
- No direct file system access
- Communication via postMessage only
- CSP enforced

## Testing Strategy

### Test Structure

**Unit Tests:**
- Location: `src/test/suite/`
- Framework: Mocha + Chai
- DOM Testing: JSDOM
- Coverage: NYC

**Integration Tests:**
- VS Code Extension Test Runner
- Webview interaction tests
- Configuration tests

**Web Extension Tests:**
- Browser: Chromium (via vscode-test-web)
- Entry: `dist/web/test/suite/index.js`

## Deployment Architecture

### Distribution

**Package:**
- .vsix file
- Published to VS Code Marketplace
- Publisher: tonybaloney

**Installation:**
- Marketplace UI
- Command line: `ext install tonybaloney.vscode-pets`

### Update Strategy

- Auto-update via VS Code
- Webview panels serialized/restored
- State preserved across updates

## Development Workflow

### Build Process

```bash
npm run compile  # Compile all
├── compile:panel      # Webpack panel
├── compile:extension  # TSC extension
├── compile:test       # TSC tests
└── compile:web        # Webpack web extension
```

### Watch Mode

```bash
npm run watch      # TSC watch extension
npm run watch:web  # Webpack watch web
```

### Testing

```bash
npm test              # Desktop tests
npm run test:web      # Web extension tests
npm run test:coverage # With coverage
```

### Linting

```bash
npm run lint       # Check
npm run lint:fix   # Auto-fix
```

## Extensibility Points

### Adding New Pets

1. Create pet class in `src/panel/pets/{petname}.ts`
2. Add to `PetType` enum
3. Implement `IPetType` interface
4. Register in pet factory
5. Add media assets: `media/{petname}/{color}/*.gif`
6. Add to package.json configuration

### Adding New Themes

1. Add to `Theme` enum
2. Create `{Name}ThemeInfo` class
3. Register in `THEMES` map
4. Create 16 PNG assets in `media/backgrounds/{name}/`
5. Add to package.json configuration

### Adding New Effects

1. Create effect class in `src/panel/effects/{name}.ts`
2. Implement `Effect` interface
3. Assign to theme in themes.ts
4. Canvas-based rendering

## Known Limitations

- Maximum pets: ~50 (performance degrades)
- Webview memory usage grows with pet count
- No multi-monitor support for panel position
- Effects require modern browser (canvas support)
- Asset size: ~10MB total (all themes + pets)

## Future Architecture Considerations

- WebGL for effects performance
- Virtual scrolling for large pet collections
- Lazy asset loading
- Pet behavior AI/ML
- Multi-user synchronization
- Custom pet sprite upload
