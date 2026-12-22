# Lesson 9: Step 2 view: the ordered plan

> Your picks become a checklist grouped into stages, each with steps you can expand and a box you can tick.

**SDLC phase: Build (features).** This is the app's core feature. Most of the CSS from lesson 5
comes to life here.

## The code

### Empty state first
```js
function drawPlan(){
  const list=chosen();
  if(!list.length){$('plan').innerHTML='<p class="empty">Nothing ticked yet. Go to Step 1 ...</p>';return;}
```
Always handle "nothing to show" with a helpful message instead of a blank box.

### Group by stage
```js
  const stages=[...new Set(list.map(s=>s.st))].sort((a,b)=>a-b);
```
`list.map(s=>s.st)` gives every stage number, e.g. `[1,1,1,2,2,3,...]`. `new Set` keeps
unique ones, and `.sort((a,b)=>a-b)` sorts them as numbers. (Plain `.sort()` sorts as text,
so 10 would come before 2.) Stages you have no services in are skipped automatically.

### One item
For each stage it writes a heading `ST[st]`, then an `<li>` per service:
```js
<li class="it${isDone(s.id)?' done':''}" id="it-${s.id}">
  <button class="ck" data-id="${s.id}" aria-pressed="${isDone(s.id)}" aria-label="Mark ${s.n} as updated">${tick}</button>
  <details><summary><span class="nm">${s.n}</span><span class="tag${s.r==='u'?' u':''}">${R[s.r]}</span> ...</summary>
    <div class="body"><dl class="meta"><dt>Time</dt><dd>${s.t}</dd>...</dl>
      <ol>${s.steps.map(x=>`<li>${x}</li>`).join('')}</ol>
      ${s.url?`<a class="btn sm" href="${s.url}" target="_blank" rel="noopener">Open official site...</a>`:''}
```
- `data-id` stores the service id on the button, so the click handler knows which one was tapped.
- `aria-pressed` makes the button a **toggle** for screen readers ("pressed / not pressed").
- `aria-label` gives it a spoken name, because the button only contains an icon.
- `<dl>` (description list) is the right element for label/value pairs.
- `${s.url?...:''}` is a **ternary**: show the link only if the service has a URL.
- `target="_blank" rel="noopener"` opens a new tab without giving that site access to this page.

### The final step
```js
  const all=list.every(s=>isDone(s.id));
  html+=`... Let the old SIM go ... ${all?'Everything is moved. Wait one week...':'Only after every box above is ticked...'}`;
```
`every` is true only if *all* items are done. The text changes to match.

### Ticking an item
```js
$('plan').addEventListener('click',e=>{
  const b=e.target.closest('button.ck');if(!b)return;
  const id=b.dataset.id;
  state.done=isDone(id)?state.done.filter(x=>x!==id):[...state.done,id];save();
  const open=[...document.querySelectorAll('#plan details[open]')].map(x=>x.closest('li').id);
  drawPlan();
  open.forEach(i=>{const el=document.querySelector(`#${i} details`);if(el)el.open=true;});
  const nb=document.querySelector(`#it-${id} .ck`);if(nb)nb.focus();
});
```
- Event delegation again. `closest('button.ck')` finds the tick button even if you clicked the
  SVG inside it.
- Toggle the id in `state.done`, save, redraw.
- **Redrawing destroys the old HTML**, so two details would be lost without the extra lines:
  which `<details>` were open (remember them and re-open them after the redraw) and where
  keyboard focus was (move it back to the same button). Without this, a keyboard user would be
  thrown back to the top of the page on every tick.

The start-up line is now `drawGroups();drawPlan();`.

## Try it

Tick a service in the plan: it fades and gets struck through. Expand one, tick another: the
open one stays open. Untick a service in the picker and reload: it leaves the plan.
