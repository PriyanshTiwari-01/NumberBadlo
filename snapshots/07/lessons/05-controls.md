# Lesson 5: Chips, buttons, plan list and responsive rules

> The last of the CSS: custom checkboxes, buttons, the plan list, expanding details, and phone rules.

**SDLC phase: Build (UI).** These styles are for elements JavaScript will create in milestones
8 and 9, so the CSS is ready before the HTML that uses it.

## The code

### Chips: custom-looking checkboxes that are still real checkboxes
```css
.chip{position:relative}
.chip input{position:absolute;opacity:0;inset:0;margin:0;cursor:pointer}
.chip span::before{content:"";width:16px;height:16px;border:2px solid var(--soft);border-radius:4px}
.chip input:checked+span{border-color:var(--ink);...}
.chip input:checked+span::before{background:var(--ink);...}
```
The trick: the real `<input type="checkbox">` is stretched over the whole chip (`inset:0`)
and made invisible (`opacity:0`). Clicking anywhere on the chip clicks the real checkbox,
so the keyboard and screen readers still work. The visible box is a `::before` drawing.
`input:checked+span` means "the span right after a checked input". That's how the look
follows the state with no JavaScript.

### Buttons
```css
.btn{...min-height:44px;...display:inline-flex;align-items:center;gap:6px}
.btn.main{background:var(--ink);color:var(--bg)}
.btn.sm{min-height:40px;padding:0 14px;font-size:15px}
```
One base class plus **modifier classes** (`main`, `sm`). `.btn` also works on an `<a>` link
(the "Open official site" button), which is why it sets `text-decoration:none`.

### The plan list
```css
ol.items{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.it{display:grid;grid-template-columns:44px minmax(0,1fr);gap:10px;...}
.it.done{opacity:.62}
.it.done .nm{text-decoration:line-through}
```
- Each item is a two-column **CSS grid**: a 44px tick box, then the rest (`1fr` = all the
  remaining space).
- A finished item gets the class `done`: faded and struck through.

```css
.ck svg{opacity:0}
.it.done .ck{background:var(--ink);border-color:var(--ink)}
.it.done .ck svg{opacity:1}
```
The tick mark is always in the HTML. CSS just shows it when the item is done.

### Expand/collapse with `<details>`
```css
details summary{list-style:none;cursor:pointer;...}
details summary::-webkit-details-marker{display:none}
details[open] .more{visibility:hidden}
```
`<details>`/`<summary>` is HTML's built-in expandable section: no JS needed. These rules
hide the default triangle and the word "Steps" once it's open.

### Small pieces
`.tag` (pill labels like "Urgent"), `.tag.u` (orange for urgent), `.meta` (a two-column
"Time / You need" grid), `.toast` (green message text).

### Responsive and motion rules
```css
@media(max-width:600px){.read{text-align:left}.top{align-items:flex-start}.more{display:none}}
@media(prefers-reduced-motion:reduce){.ptr,.seg{transition:none}}
```
- **Media queries** apply rules only when a condition is true. On screens 600px or narrower,
  the counter aligns left under the title.
- People who switch on "reduce motion" in their OS settings get no sliding animations.

## Try it

Nothing new is visible yet. Open DevTools → toggle device toolbar (Ctrl+Shift+M) and pick a
phone to see the header rearrange.
