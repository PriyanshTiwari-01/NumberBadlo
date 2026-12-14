# Lesson 3: Design tokens, fonts and page layout

> CSS arrives: a font, a colour palette that switches between light and dark, and the page layout.

**SDLC phase: Design.** The visual design is written as a small system of named values
(tokens) that every later style reuses.

## What this commit adds

- A Google Fonts link for **Geist**.
- A `<style>` block with a design brief comment, colour tokens and base layout.

## The code

### Loading the font
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&display=swap" rel="stylesheet">
```
`preconnect` opens the network connection early so the font arrives sooner.
`wght@400;500;600` downloads only the three weights used. `display=swap` shows a fallback
font immediately and swaps to Geist when it loads, so text is never invisible.

### The design brief
The `/* VOICE ... IDEA ... */` comment is the design intent in six lines. Code comments can
hold decisions, not just explanations.

### Colour tokens (CSS custom properties)
```css
:root{color-scheme:light dark;--bg:light-dark(#e9eaec,#141517);--ink:light-dark(#111214,#ececed); ... --or:#ff4f00; ...}
```
- `:root` is the `<html>` element. Variables defined here are available everywhere.
- `--bg`, `--ink`, `--soft`... are **custom properties**. You use them with `var(--bg)`.
- `light-dark(A, B)` picks A in light mode and B in dark mode, following the phone or
  computer's setting. `color-scheme:light dark` switches that on.
- `--or` (orange) has one value: it's the accent colour for both themes.

```css
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
```
Lets you force a theme by setting `data-theme="dark"` on `<html>`.

### Base layout
```css
*{box-sizing:border-box;min-width:0}
```
`border-box` makes `width` include padding and border, which is much easier to reason about.
`min-width:0` stops long words from stretching flex and grid items wider than their box.

```css
body{background:var(--bg);color:var(--ink);font:16px/1.55 "Geist",system-ui,...;overflow-x:clip}
.wrap{max-width:880px;margin:0 auto;padding:clamp(20px,4vw,44px) max(4vw,16px) 48px}
```
- `font:16px/1.55` means 16px text with line height 1.55.
- `margin:0 auto` centres the 880px column.
- `clamp(min, preferred, max)` gives fluid sizes: padding grows with the screen (`4vw` is 4%
  of the viewport width) but never below 20px or above 44px.

```css
h1{font-size:clamp(32px,6vw,46px); ...}
.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px 32px}
.read b{... font-variant-numeric:tabular-nums}
```
- `.top` is a **flexbox** row: title on the left, counter on the right. `flex-wrap` lets the
  counter drop under the title on narrow screens.
- `tabular-nums` makes every digit the same width, so "9 of 12" → "10 of 12" doesn't jiggle.

## Try it

Switch your system between light and dark mode and reload. The page follows it.
