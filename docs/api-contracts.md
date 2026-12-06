# API Contracts - VS Code Pets Extension

## Extension Commands

| Command | Description | Handler Location |
|---------|-------------|------------------|
| `vscode-pets.start` | Start pet coding session | extension.ts:300 |
| `vscode-pets.spawn-pet` | Spawn additional pet with user selection | extension.ts:555 |
| `vscode-pets.delete-pet` | Remove a specific pet | extension.ts:386 |
| `vscode-pets.remove-all-pets` | Remove all pets | extension.ts:665 |
| `vscode-pets.throw-ball` | Throw ball for pets to chase | extension.ts:377 |
| `vscode-pets.roll-call` | Display all pet names | extension.ts:401 |
| `vscode-pets.export-pet-list` | Export pet collection to JSON | extension.ts:414 |
| `vscode-pets.import-pet-list` | Import pet collection from JSON | extension.ts:457 |
| `vscode-pets.throw-with-mouse` | Enable throwing ball with mouse | Internal |

## Extension → Webview Messages

Messages sent from extension host to webview panel:

| Command | Payload | Purpose |
|---------|---------|---------|
| `spawn-pet` | `{type, color, name}` | Create new pet in webview |
| `set-size` | `{size}` | Update pet size |
| `delete-pet` | `{name, type, color}` | Remove specific pet |
| `reset-pet` | - | Remove all pets |
| `throw-ball` | - | Trigger ball throwing animation |
| `list-pets` | - | Request pet list from webview |
| `roll-call` | - | Show all pet names |
| `tick` | - | Animation frame update (100ms interval) |
| `throw-with-mouse` | `{enabled}` | Toggle mouse throwing |
| `disable-effects` | `{disabled}` | Toggle effects |

## Webview → Extension Messages

Messages sent from webview to extension host:

| Command | Payload | Purpose |
|---------|---------|---------|
| `alert` | `{text}` | Show error message |
| `info` | `{text}` | Show information message |
| `list-pets` | CSV pet list | Return pet inventory |

## State Management (GlobalState/Memento)

| Key | Type | Purpose |
|-----|------|---------|
| `vscode-pets.extra-pets.types` | `PetType[]` | Persisted pet types |
| `vscode-pets.extra-pets.colors` | `PetColor[]` | Persisted pet colors |
| `vscode-pets.extra-pets.names` | `string[]` | Persisted pet names |

**Sync Enabled:** These keys are synchronized across devices via Settings Sync.

## Configuration Settings

| Setting | Type | Default | Description |
|---------|------|---------|-------------|
| `vscode-pets.petType` | `PetType` | `cat` | Default pet type |
| `vscode-pets.petColor` | `PetColor` | `brown` | Default pet color |
| `vscode-pets.petSize` | `PetSize` | `nano` | Pet size (nano/small/medium/large) |
| `vscode-pets.theme` | `Theme` | `none` | Background theme |
| `vscode-pets.position` | `ExtPosition` | `explorer` | Extension position (panel/explorer) |
| `vscode-pets.throwBallWithMouse` | `boolean` | `false` | Enable mouse ball throwing |
| `vscode-pets.disableEffects` | `boolean` | `false` | Disable visual effects |

## Webview Architecture

**Dual-Mode Support:**
1. **Panel Mode:** Standalone webview panel (ViewColumn.Two)
2. **Explorer Mode:** Embedded webview view in Explorer sidebar

**Webview Container Classes:**
- `PetPanel`: Manages webview panel mode
- `PetWebviewViewProvider`: Manages explorer view mode
- `PetWebviewContainer`: Base class with shared logic

**Tick System:**
- 100ms interval (setInterval)
- Only ticks when webview is visible
- Sends `tick` message to webview for animation updates

## Media Asset Loading

**Base URI Pattern:**
```
vscode-webview://[id]/media/[petType]/[asset]
```

**Icon Path Resolution:**
1. Try: `media/{petType}/icon_{color}.png`
2. Fallback: `media/{petType}/icon.png`
3. Fallback: `media/cat.svg`

**Theme Asset Pattern:**
```
media/backgrounds/{theme}/
  - background-{light|dark}-{size}.png
  - foreground-{light|dark}-{size}.png
```

## Security

- CSP (Content Security Policy) enforced
- Nonce-based script loading
- LocalResourceRoots restricted to `media/` directory
- Scripts enabled but constrained

## Lifecycle

**Activation:**
- Triggered by commands or `onStartupFinished`
- Registers all commands
- Creates status bar item
- Registers webview providers
- Loads persisted pet collection

**Serialization:**
- Webview panels can be serialized/deserialized
- State restored from configuration and memento
- Pets respawned on reload
