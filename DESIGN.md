# Design System: 生命观测台 | LIFE OBSERVATORY TERMINAL

## 1. Visual Theme & Atmosphere

A high-contrast CRT surveillance terminal engineered for raw cognitive telemetry observation.
The interface rejects all consumer UI conventions — no shadows, no rounded corners, no gradients.
Every pixel simulates a cold-war-era mainframe monitor: phosphor glow, scanline degradation, mechanical noise.

- **Density:** Cockpit Dense (9/10) — telemetry saturates the viewport
- **Variance:** Predictable Symmetric (2/10) — military-grade grid determinism
- **Motion:** Static Restrained (2/10) — typewriter tick only, no cinematic flourishes
- **Atmosphere:** Declassified bunker terminal. Fluorescent green phosphor on dead black glass.
  Every element framed by ASCII brackets. No warmth. No humanity. Pure data.

## 2. Color Palette & Roles

- **Void Black** (#000000) — CRT glass substrate. The dead pixel abyss.
- **Phosphor Green** (#00FF00) — Primary emissive text, borders, structural lines, cursor blink
- **Dim Phosphor** (rgba(0, 255, 0, 0.15)) — Scanline overlay, inactive element borders
- **Hot Phosphor** (#4AF626) — Active status indicator only (single UI element per brutalist directive)
- **Dead Pixel** (rgba(0, 255, 0, 0.05)) — Grid cell fills, separator backgrounds
- **Error Red** (#FF2A2A) — Critical alert marker, system failure indicator

Banned: Gradients. Drop shadows. Translucency layers beyond scanline/noise overlays.
Banned: Any color not in the above palette.

## 3. Typography Rules

- **Display/Macro:** `JetBrains Mono`, `IBM Plex Mono`, `Courier New`, monospace — `clamp(3rem, 8vw, 8rem)`, track-tight (`-0.04em`), line-height `0.9`, uppercase
- **Body/Telemetry:** `JetBrains Mono`, `IBM Plex Mono`, monospace stack — fixed `0.8rem` to `0.9rem`, track-wide (`0.08em`), line-height `1.4`, uppercase
- **Data/Numbers:** Monospace exclusively — all numeric telemetry values at `2rem` to `4rem`
- **Banned:** Inter, any sans-serif, any serif, any variable-width font. Monospace or nothing.

## 4. Component Stylings

### Buttons (Decision-Button-Group)
Flat 1px phosphor-green border on void black. No fill. No radius. No shadow.
Active/Press: Background inverts to phosphor green, text becomes void black.
Hover: 1px border expands to 2px. Text remains phosphor green.
Width: `220px` minimum. Height: `48px`. Letter-spacing: `0.15em`. Uppercase.

### Container (Causal-Container)
Max-width: `900px`. Centered. 2px phosphor-green border. No padding at edges — internal
content padded at `2rem`. ASCII corner brackets rendered via pseudo-elements.

### Output Block (Truth-Output-Block)
2px phosphor-green border-left. Void black background with dim phosphor grid lines.
Monospace 1.1rem. Preceded by `>>>` prefix in hot phosphor. Line-height `1.8`.
Cursor rendered as blinking `█` glyph in phosphor green.

### Cards / Data Panels
Replaced entirely by border-top dividers (`2px solid #00FF00`) and negative space.
No card elevation. No background fill beyond dead-pixel dim.

### Dividers
Full-width horizontal rules: `2px solid #00FF00` for section breaks, `1px dashed` for sub-sections.

## 5. Layout Principles

- Strict CSS Grid with `gap: 1px` acting as phosphor border lines between cells
- Max-width containment: `900px` centered for all primary content
- Vertical rhythm: sections separated by `3rem` gaps with full-width `2px` phosphor rules
- Absolute rejection of `border-radius`, `box-shadow`, `backdrop-filter`, `gradient`
- All ASCII framing (`[`, `]`, `<`, `>`, `>>>`, `///`) rendered as structural elements
- Mechanical registration marks (`®`, `©`, `™`) used as geometric anchors, not legal text

## 6. Motion & Interaction

- **Typewriter Tick:** Single-character reveal at 60–100ms per character for status lines
- **Cursor Blink:** CSS `@keyframes blink` — 1s step-end cycle on terminal cursor glyph
- **Scanline Scroll:** Fixed pseudo-element `repeating-linear-gradient` at 4px interval, `0.08` opacity
- **Noise Overlay:** Fixed SVG `feTurbulence` filter at `0.04` opacity across entire viewport
- **Banned:** Spring physics, staggered reveals, hover scale transforms, color transitions

## 7. CRT Post-Processing Stack

Applied as fixed overlays in z-index stack:

1. **Scanlines:** `repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.15) 2px, rgba(0,0,0,0.15) 4px)` — full viewport
2. **Noise:** SVG `feTurbulence` with `feColorMatrix` — `opacity: 0.04`, `pointer-events: none`
3. **Phosphor Flicker:** CSS animation subtle opacity oscillation `0.97`–`1.0` at `0.05s` interval
4. **Screen Curve:** Optional `radial-gradient` vignette — transparent center to `rgba(0,0,0,0.4)` edges

## 8. Semantic HTML Vocabulary

- `<samp>` — System output, telemetry readings
- `<kbd>` — User input prompts, key commands
- `<output>` — Computed parameter values
- `<data>` — Numeric telemetry with `value` attribute
- `<dl>` / `<dt>` / `<dd>` — Parameter name/value pairs
- `<hr>` — Section dividers between operational units

## 9. Anti-Patterns (Banned)

- No `border-radius` anywhere — 90-degree corners exclusively
- No `box-shadow` or `text-shadow` — flat emissive display
- No `gradient` (`linear-gradient`, `radial-gradient`) except scanline/vignette overlays
- No `Inter` or any sans-serif font — monospace exclusively
- No emojis, no icons, no decorative imagery
- No rounded cards, no glassmorphism, no translucency
- No centered hero layouts — terminal left-aligns all telemetry
- No 3-column equal card grids
- No AI copywriting ("Seamless", "Unleash", "Next-Gen")
- No filler UI text ("Scroll to explore", bouncing arrows)
- No custom mouse cursors
- No color outside the 6-color phosphor palette
