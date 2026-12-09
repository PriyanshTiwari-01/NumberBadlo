# Lesson 4: Gauge, safety note, tabs and panels

> The page's main parts get their look: the progress scale, the safety card, pill tabs and white panels.

**SDLC phase: Build (UI).** Each CSS rule styles one component from lesson 2.

## The code

### The gauge
```css
.scale{position:relative;display:flex;gap:3px;height:34px}
.seg{flex:1;background:var(--track);border-radius:3px;transition:background .25s}
.seg.on{background:var(--ink)}
```
- The scale is a flex row. Each `.seg` (one per service) has `flex:1`, so they share the
  width equally whether there are 5 services or 23.
- `.seg.on` means "a segment that also has the class `on`": a finished service, drawn dark.
- `transition:background .25s` fades the colour change instead of snapping.

```css
.ptr{position:absolute;top:-8px;bottom:-8px;width:4px;margin-left:-2px;background:var(--or);...;transition:left .35s ease}
.ptr::after{content:"";position:absolute;top:-6px;left:-5px;border:7px solid transparent;border-top-color:var(--or)}
```
- The orange pointer is placed with `position:absolute` inside the `position:relative` scale.
  JavaScript will set its `left` to a percentage (milestone 10), and `transition` slides it.
- `margin-left:-2px` (half its width) centres the line on that position.
- `::after` makes the little triangle on top. It's a classic CSS trick: a zero-size box with
  thick borders where only the top border has a colour draws a downward triangle.

### Safety note
```css
.safe{display:flex;gap:10px;align-items:flex-start;background:var(--panel);border:1px solid var(--line);border-radius:10px;...}
.safe svg{flex:none;margin-top:2px}
```
Icon and text side by side. `flex:none` stops the icon from shrinking when space is tight.

### Tabs
```css
.tab{...min-height:44px;padding:0 18px;border-radius:999px;...}
.tab[aria-selected=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
```
- `min-height:44px` is the recommended minimum touch target size for fingers.
- `border-radius:999px` turns a box into a pill.
- `[aria-selected=true]` is an **attribute selector**: the selected tab is styled from the
  same attribute that tells screen readers it's selected. One source of truth.

### Keyboard focus
```css
.tab:focus-visible,.btn:focus-visible,...{outline:3px solid var(--or);outline-offset:2px}
```
`:focus-visible` shows a thick orange ring when you move with the keyboard, but not when
you click with a mouse. Never remove focus styles without replacing them.

### Panels
```css
.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:clamp(16px,3vw,26px)}
```

## Try it

The gauge is still empty (JS fills it later). To preview it, open DevTools, select
`#scale`, and paste this into its HTML: `<div class="seg on"></div><div class="seg"></div><div class="ptr" style="left:50%"></div>`.
