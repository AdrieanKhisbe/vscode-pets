---
stepsCompleted: [1]
inputDocuments:
  - path: "_bmad-output/planning-artifacts/research/technical-pixel-art-generation-research-2025-12-31.md"
    type: "research"
    description: "Technical research on pixel art generation tools and workflows"
  - path: "docs/architecture.md"
    type: "architecture"
    description: "Complete VS Code Pets system architecture"
  - path: "docs/image-background-handling-deep-dive.md"
    type: "deep-dive"
    description: "Comprehensive guide to theme system and asset loading"
  - path: "docs/project-overview.md"
    type: "overview"
    description: "High-level project summary and tech stack"
  - path: "docs/api-contracts.md"
    type: "api"
    description: "Extension commands, messages, and state management"
workflowType: 'prd'
lastStep: 'initialization'
project: 'vscode-pets-and-co'
product_name: 'VS Code Pets - Pixel Art Generation Integration'
date: '2025-12-31'
pm_name: 'Adriean'
stakeholders: ['Extension Users', 'Contributors', 'Asset Creators']
---

# Product Requirements Document: Pixel Art Generation for VS Code Pets

**Version:** 1.0 (Draft)
**Date:** 2025-12-31
**Product Manager:** Adriean
**Status:** In Progress - Step 1 Complete

---

## Document Status

This PRD is currently in development. The following steps have been completed:

- ✅ Step 1: Workflow Initialization - Input documents loaded

**Next Steps:**
- Step 2: Project Discovery
- Step 3: Feature Definition
- Step 4: Requirements Gathering
- Step 5: Non-Functional Requirements
- Step 6: Success Metrics
- Step 7: Dependencies & Constraints
- Step 8: Risk Assessment
- Step 9: Stakeholder Review
- Step 10: Finalization
- Step 11: PRD Complete

---

## Executive Summary

[To be completed in Step 2: Project Discovery]

---

## Project Context

### Current System Overview

VS Code Pets is a TypeScript-based VS Code extension that provides interactive pet companions within the IDE. The extension features:

**Architecture:**
- Dual-process model: Extension Host (Node.js) + Webview (Browser)
- Communication via postMessage protocol
- Asset-based rendering system with theme support

**Current Asset System:**
- **Themes:** 6 themes (forest, castle, beach, winter, autumn, desert*)
- **Theme Assets:** 16 PNGs per theme (8 backgrounds + 8 foregrounds)
  - 4 sizes: nano, small, medium, large
  - 2 color modes: light, dark
- **Pet Types:** 24 different pet types with multiple color variants
- **Pet Sprites:** Animation GIFs stored at `media/{petType}/{color}/{animation}_{frame}.gif`
- **Total Asset Size:** ~10MB (all themes + pets)

*Note: Desert theme exists but is not versioned (personal research)

**Current Limitations:**
- All assets manually created
- No automated asset generation workflow
- Limited ability to create new themes/pets at scale
- Time-intensive asset creation process

### Research Foundation

Comprehensive technical research (815 lines, 70+ sources) has identified optimal tools and workflows for local pixel art generation:

**Recommended Hybrid Workflow:**
1. **ComfyUI** - AI-powered generation (Stable Diffusion + ControlNet)
2. **Aseprite** - Manual refinement and sprite sheet creation
3. **Python/Pillow** - Pipeline automation and batch processing

**Key Research Findings:**
- ComfyUI provides best quality/control balance for AI generation
- Hardware requirements: 8-16GB VRAM GPU (RTX 4080/4090 optimal)
- Hybrid approach (AI + manual refinement) yields best results
- PNG format mandatory (lossless preservation)
- Batch processing enables 10x productivity gain

---

## Problem Statement

[To be completed in Step 2: Project Discovery]

---

## Goals & Objectives

[To be completed in Step 3: Feature Definition]

---

## Target Users

[To be completed in Step 2: Project Discovery]

---

## Feature Requirements

[To be completed in Step 3-4: Feature Definition & Requirements Gathering]

---

## Non-Functional Requirements

[To be completed in Step 5: Non-Functional Requirements]

---

## Success Metrics

[To be completed in Step 6: Success Metrics]

---

## Dependencies & Constraints

[To be completed in Step 7: Dependencies & Constraints]

---

## Risks & Mitigation

[To be completed in Step 8: Risk Assessment]

---

## Open Questions

[To be accumulated throughout the workflow]

---

## Appendix

### Input Documents Loaded

1. **Technical Research** (815 lines)
   - Tool comparison: ComfyUI, AUTOMATIC1111, Aseprite, Browser tools, Python/Pillow
   - Technology stack analysis: AI models, frameworks, libraries
   - Integration patterns: CLI/API capabilities, batch processing
   - Architecture patterns: GPU requirements, performance benchmarks
   - Implementation roadmap: 5-week timeline with phases

2. **Architecture Documentation**
   - Dual-process model: Extension Host + Webview
   - Build configuration: Webpack dual configuration
   - Asset management: Media directory structure
   - State persistence: GlobalState/Webview State
   - Security model: CSP, sandboxing

3. **Image & Background Handling Deep-Dive**
   - Theme system: 6 themes with multi-layer backgrounds
   - Image URL patterns: `{basePetUri}/backgrounds/{theme}/background-{light|dark}-{size}.png`
   - Floor levels: Size-specific Y-coordinates per theme
   - Visual effects: Snow, stars, leaves
   - Adding new themes: 5-step process documented

4. **Project Overview**
   - Tech stack: TypeScript 4.7.4, VS Code Extension API ^1.73.0, Webpack 5.95.0
   - 24 pet types with unique behaviors
   - Asset structure: 96 background PNGs + pet sprites
   - Development workflow: Build, test, lint commands
   - Performance: Extension ~5MB RAM, Webview ~20-50MB

5. **API Contracts**
   - 9 extension commands (spawn-pet, delete-pet, throw-ball, etc.)
   - Extension ↔ Webview messaging protocol
   - Configuration settings: petType, petColor, petSize, theme, position
   - State management: GlobalState keys synchronized across devices

---

**End of PRD (In Progress)**
