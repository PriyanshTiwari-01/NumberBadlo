# Lesson 8: Step 1 view: pick what you use

> The first thing you can click: grouped checkboxes built from the data, and ticks that are remembered.

**SDLC phase: Build (features).** Data plus state turn into HTML on the screen. This is called
**rendering**.

## The code

### Drawing the groups
```js
function drawGroups(){
  $('groups').innerHTML=Object.keys(G).map(g=>`<fieldset><legend>${G[g]}</legend><div class="chips">${
    S.filter(s=>s.g===g).map(s=>`<label class="chip"><input type="checkbox" id="pk-${s.id}" value="${s.id}" ${state.sel.includes(s.id)?'checked':''}><span>${s.n}</span></label>`).join('')
  }</div></fieldset>`).join('');
}
```
Read it from the outside in:
1. `Object.keys(G)` → `['gov','money','apps','life']`.
2. For each group, make a `<fieldset>` with a `<legend>` title (e.g. "Money").
3. Inside, `S.filter(s=>s.g===g)` takes only that group's services, and `.map(...)` turns each
   into a chip: `<label><input type="checkbox"><span>Name</span></label>`.
4. `state.sel.includes(s.id)?'checked':''` adds `checked` if you picked it.
5. `.join('')` glues the array of strings into one string, and `innerHTML=` puts it on the page.

The backticks `` `...${x}...` `` are **template literals**: strings where `${...}` inserts a value.

Wrapping the input in a `<label>` means clicking the name ticks the box. `<fieldset>` +
`<legend>` tells screen readers "these checkboxes belong to *Money*".

### Reacting to ticks: event delegation
```js
$('groups').addEventListener('change',e=>{
  const id=e.target.value;if(!id)return;
  state.sel=e.target.checked?[...new Set([...state.sel,id])]:state.sel.filter(x=>x!==id);
  state.done=state.done.filter(x=>state.sel.includes(x));save();
});
```
- One listener on the parent `#groups` instead of 23 listeners on 23 checkboxes. Events
  **bubble up** from the checkbox to its parents, and `e.target` says which box changed.
  This is **event delegation**, and it keeps working when `innerHTML` replaces the checkboxes.
- Ticked: add the id. `new Set(...)` removes duplicates, and `[...set]` turns it back into an array.
- Unticked: `filter` keeps every id except this one.
- `state.done=...` drops "done" marks for services you no longer use. Then `save()`.

### Temporary start-up line
```js
drawGroups();
```
Draws the picker once on load. In lesson 11 this becomes `render()`, which draws everything.

## Try it

Tick and untick a few chips, then reload: your choices stay. Look in DevTools →
Application → Local Storage → `numberbadlo.v1` to see the saved JSON.
