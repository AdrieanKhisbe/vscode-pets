# VS Code Pets - AI-Generated Documentation Index

**Generated:** 2025-12-31
**Project:** vscode-pets-and-co
**Type:** VS Code Extension (TypeScript)
**Scan Level:** Exhaustive

---

## 📋 Quick Navigation

### Core Documentation

- **[Project Overview](./project-overview.md)** - High-level project summary, tech stack, structure
- **[Architecture](./architecture.md)** - Complete system architecture and design patterns
- **[API Contracts](./api-contracts.md)** - Extension commands, messages, and state management

### Deep Dives

- **[Image & Background Handling](./image-background-handling-deep-dive.md)** - Complete guide to theme system, asset loading, and visual effects

### Existing Documentation

- **[Index](./index.md)** - User-facing documentation index
- **[Getting Started](./getting-started.md)** - User guide
- **[Contributing](./contributing.md)** - Contribution guidelines
- **[Pets](./pets.md)** - Pet types documentation
- **[Themes](./themes.md)** - Theme documentation
- **[Credits](./credits.md)** - Contributors

---

## 📊 Project Classification

**Repository Structure:** Monolith
**Project Type:** VS Code Extension
**Primary Language:** TypeScript 4.7.4
**Build Tool:** Webpack 5.95.0
**Platform:** VS Code Extension API ^1.73.0

---

## 🏗️ Architecture Summary

### Dual-Process Model

```
Extension Host (Node.js)          Webview (Browser)
┌──────────────────────┐          ┌──────────────────────┐
│ Commands & Config    │◄────────►│ Pet Rendering        │
│ State Persistence    │ Messages │ Animations           │
│ Webview Lifecycle    │          │ Theme Application    │
└──────────────────────┘          └──────────────────────┘
```

### Key Components

1. **Extension Host** (`src/extension/extension.ts`)
   - Command registration
   - Configuration management
   - State persistence via GlobalState
   - Webview panel/view management

2. **Webview UI** (`src/panel/main.ts`)
   - Pet rendering and animations
   - Theme background application
   - Visual effects (snow, stars, leaves)
   - Ball throwing physics

3. **Type System** (`src/common/types.ts`)
   - PetType, PetColor, PetSize enums
   - Theme and ColorThemeKind enums
   - WebviewMessage protocol

4. **Theme System** (`src/panel/themes.ts`)
   - 6 themes: forest, castle, beach, winter, autumn, desert
   - Multi-layer backgrounds (background + foreground)
   - Light/dark mode support
   - Size-responsive assets

5. **Pet Implementations** (`src/panel/pets/`)
   - 24 pet types with unique behaviors
   - State machines for animations
   - Social behaviors (friendship, chasing)

---

## 🎨 Theme & Asset System

### Background Themes

- **forest** - StarEffect
- **castle** - No effect
- **beach** - StarEffect
- **winter** - SnowEffect
- **autumn** - LeafEffect
- **desert** - No effect

### Asset Structure

```
media/
├── backgrounds/           96 PNGs total
│   ├── forest/           16 images (8 bg + 8 fg)
│   ├── castle/           16 images
│   ├── beach/            16 images
│   ├── winter/           16 images
│   ├── autumn/           16 images
│   └── desert/           16 images
├── cat/, dog/, ...       24 pet directories
│   ├── brown/            Animation GIFs
│   ├── black/            Animation GIFs
│   └── icon.png          Pet icon
└── reset.css, pets.css   Styles
```

### Image URL Pattern

**Background:**
```
{basePetUri}/backgrounds/{theme}/background-{light|dark}-{size}.png
```

**Foreground:**
```
{basePetUri}/backgrounds/{theme}/foreground-{light|dark}-{size}.png
```

**Pet Sprite:**
```
{basePetUri}/{petType}/{color}/{animation}_{frame}.gif
```

---

## 🔌 API Reference

### Extension Commands

| Command | Description |
|---------|-------------|
| `vscode-pets.start` | Start pet coding session |
| `vscode-pets.spawn-pet` | Spawn additional pet |
| `vscode-pets.delete-pet` | Remove specific pet |
| `vscode-pets.remove-all-pets` | Remove all pets |
| `vscode-pets.throw-ball` | Throw ball for pets |
| `vscode-pets.roll-call` | Display all pet names |
| `vscode-pets.export-pet-list` | Export to JSON |
| `vscode-pets.import-pet-list` | Import from JSON |

### Extension → Webview Messages

- `spawn-pet` - Create new pet
- `delete-pet` - Remove pet
- `throw-ball` - Trigger ball animation
- `tick` - Animation frame (100ms interval)
- `reset-pet` - Remove all pets
- `throw-with-mouse` - Toggle mouse throwing
- `disable-effects` - Toggle visual effects

### Webview → Extension Messages

- `alert` - Show error message
- `info` - Show information message
- `list-pets` - Return pet inventory

---

## 📁 Source Structure

```
src/
├── common/              Shared types and utilities
│   ├── types.ts         Core enums and interfaces
│   ├── names.ts         Pet name generation
│   └── localize.ts      i18n utilities
├── extension/           Extension host (Node.js)
│   └── extension.ts     Main extension file (1,300 lines)
├── panel/               Webview UI (Browser)
│   ├── main.ts          Webview entry point
│   ├── themes.ts        Theme system
│   ├── pets.ts          Pet factory
│   ├── ball.ts          Ball physics
│   ├── states.ts        State management
│   ├── sequences.ts     Animation sequences
│   ├── effects/         Visual effects
│   │   ├── effect.ts    Effect interface
│   │   ├── snow.ts      SnowEffect
│   │   ├── stars.ts     StarEffect
│   │   └── leaves.ts    LeafEffect
│   └── pets/            Pet implementations
│       ├── basepettype.ts  Base pet class
│       ├── cat.ts       Cat implementation
│       ├── dog.ts       Dog implementation
│       └── ...          22 more pet types
└── test/                Test suite
    └── suite/           Test files
```

---

## 🔧 Development Workflow

### Build

```bash
npm run compile          # Build all components
npm run watch            # Watch extension
npm run watch:web        # Watch web extension
```

### Test

```bash
npm test                 # Run desktop tests
npm run test:web         # Run web extension tests
npm run test:coverage    # Run with coverage
```

### Lint

```bash
npm run lint             # Check code
npm run lint:fix         # Auto-fix issues
```

---

## 💾 State Management

### GlobalState (Synced across devices)

```typescript
{
  "vscode-pets.extra-pets.types": PetType[],
  "vscode-pets.extra-pets.colors": PetColor[],
  "vscode-pets.extra-pets.names": string[]
}
```

### Webview State

```typescript
{
  petStates: [{
    petName: string,
    petColor: PetColor,
    petType: PetType,
    petState: number,
    petFriend?: string,
    elLeft: string,
    elBottom: string
  }],
  petCounter: number
}
```

---

## 🎯 Key Files by Purpose

### Want to understand...

**...how the extension activates?**
→ `src/extension/extension.ts` (line 298: `activate()`)

**...how pets are rendered?**
→ `src/panel/main.ts` (line 67: `addPetToPanel()`)

**...how themes work?**
→ `src/panel/themes.ts` (complete theme system)
→ `docs/image-background-handling-deep-dive.md` (comprehensive guide)

**...how commands work?**
→ `src/extension/extension.ts` (lines 299-681: command registrations)
→ `docs/api-contracts.md` (complete API reference)

**...how to add a new pet?**
→ `src/panel/pets/basepettype.ts` (base class)
→ `src/panel/pets/cat.ts` (example implementation)

**...how to add a new theme?**
→ `docs/image-background-handling-deep-dive.md` (step-by-step guide)
→ `src/panel/themes.ts` (theme registration)

---

## 🚀 Quick Start for Development

1. **Clone and Install**
   ```bash
   git clone https://github.com/tonybaloney/vscode-pets
   npm install
   ```

2. **Build**
   ```bash
   npm run compile
   ```

3. **Test**
   ```bash
   npm test
   ```

4. **Run Extension**
   - Press F5 in VS Code
   - Extension Development Host launches
   - Run command: "Pets: Start Pet Coding Session"

---

## 📚 Additional Resources

- **Repository:** https://github.com/tonybaloney/vscode-pets
- **Marketplace:** https://marketplace.visualstudio.com/items?itemName=tonybaloney.vscode-pets
- **Homepage:** https://tonybaloney.github.io/vscode-pets
- **License:** MIT

---

## 🔍 Documentation Completeness

✅ **Complete:**
- Architecture documentation
- API contracts and messaging
- Image and background handling deep-dive
- Project overview and structure
- Source tree analysis
- Development workflow

📋 **Existing (User-Facing):**
- Getting started guide
- Contribution guidelines
- Pet types reference
- Theme reference
- Credits

---

**Generated by:** AI-Powered Documentation Workflow
**Scan Type:** Exhaustive source analysis
**Files Analyzed:** 43 TypeScript files
**Documentation Generated:** 2025-12-31
