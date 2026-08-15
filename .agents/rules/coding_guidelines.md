# StudyBuddy AI Kids Coding Guidelines

## Architecture & Code Conventions
1. **ES Module Standard**:
   - Write standard modern ES modules (`export class ...`, `import ... from '...'`) for both backend Node.js and frontend client code.
   - Do NOT introduce unneeded bundlers or transpilation steps when native ESM satisfies requirements cleanly.

2. **Decoupled Finite State Machine (FSM)**:
   - Voice interaction management MUST extend `EventTarget` to decouple STT/TTS voice events from DOM elements.
   - States: `IDLE`, `LISTENING`, `PROCESSING`, `SPEAKING`, `PAUSED`, `DISABLED`.

3. **Audio Engine Protocols**:
   - Synthesize sound effects exclusively via pure Web Audio API (`AudioContext`) nodes (Oscillators, GainNodes, BiquadFilters). Avoid external binary MP3/WAV assets to ensure 100% offline reliability.

4. **Design System & Aesthetics**:
   - Use One UI 8.5 design tokens:
     - Mint Green: `#10B981` (Success / Accent)
     - Sky Blue: `#0EA5E9` (Active / Speaking)
     - Amber Glow: `#F59E0B` (Listening / Energy)
     - Dark Accent: `#0F172A` / Slate: `#64748B`
   - Use squircle borders (`border-radius: 24px` to `32px`), generous touch targets (min 48px), and high contrast WCAG AAA compliant text.
