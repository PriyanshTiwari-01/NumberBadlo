# Lesson 2: Page structure in semantic HTML

> All the page's sections now exist as HTML: gauge, safety note, tabs, two panels and a footer.

**SDLC phase: Design.** This is a wireframe made of real HTML: every box the app needs is in
place, empty, before any styling or logic.

## What this commit adds

Everything between the header and `</main>`.

## The code, piece by piece

### The gauge
```html
<div class="gauge" aria-hidden="true">
  <div class="ends"><strong>Old number</strong><strong>New number</strong></div>
  <div class="scale" id="scale"></div>
</div>
<p class="next" id="next"></p>
```
- `#scale` is empty on purpose. JavaScript fills it with one bar per service (milestone 10).
- `aria-hidden="true"` hides the gauge from screen readers. It's decoration, because the
  counter at the top already gives the same information in words.
- `#next` will show "Next up: ...".

### The safety note
```html
<div class="safe">
  <svg width="20" height="20" viewBox="0 0 24 24" ...><path d="M12 3l8 3v6..."/>...</svg>
  <div>This page never asks for an OTP, password or Aadhaar number. ...</div>
</div>
```
An inline **SVG** (vector drawing) of a shield. `path d="..."` is drawing instructions: `M`
moves the pen, `l` draws a line, `c` draws a curve. `stroke="currentColor"` makes the icon
use the same colour as the text around it.

### Tabs
```html
<div class="tabs" role="tablist">
  <button class="tab" role="tab" id="tabPick" aria-selected="false">1. What you use</button>
  <button class="tab" role="tab" id="tabPlan" aria-selected="true">2. Your plan</button>
</div>
```
HTML has no `<tabs>` element, so **ARIA roles** describe them to assistive tech: `tablist`
and `tab`, with `aria-selected` saying which one is active. They're `<button>`s, so they
work with the keyboard (Tab + Enter) for free.

### The two panels
```html
<section class="panel" id="viewPick"> ... <div id="groups"></div> ... </section>
<section class="panel" id="viewPlan"> ... <div id="plan"></div> ... </section>
```
- `#groups` will hold the service checkboxes and `#plan` the checklist. Both are filled by JS.
- The buttons (`#goPlan`, `#all`, `#none`, `#copy`, `#reset`) do nothing yet. Their ids are
  how JavaScript will find them in milestone 11.
- `<span class="toast" aria-live="polite">` is a message area for "Copied." and similar.

For now **both panels are visible**. In milestone 11 the first one gets a `hidden`
attribute and JavaScript switches between them.

### Footer
`<p class="foot">` is a disclaimer: fees and steps change, so follow the official sites.

## Why semantic elements?

`<main>`, `<section>`, `<button>`, `<h2>` carry meaning. Browsers, search engines and screen
readers understand them. A `<div onclick>` pretending to be a button doesn't get keyboard
support or the right announcements.

## Try it

Reload. You'll see headings, a paragraph and unstyled buttons. Press **Tab** repeatedly and
notice that focus moves through every button: that's semantic HTML working.
