# Lesson 7: App state saved in localStorage

> The app gets a memory: which services you picked and which you finished, kept between visits.

**SDLC phase: Build (logic).** Data (lesson 6) never changes. **State** is what changes as you
use the app. Keep them apart.

## The code

### The state object
```js
const KEY='numberbadlo.v1';
let state={sel:S.filter(s=>s.d).map(s=>s.id),done:[],view:'plan'};
```
- `sel`: ids of services you use. It starts with the defaults:
  `S.filter(s=>s.d)` keeps services where `d` is 1, then `.map(s=>s.id)` turns each object into
  just its id. Result: `['aadhaar','bank','upi','google',...]`.
- `done`: ids you've finished. Starts empty.
- `view`: which tab is open.
- `KEY` names the storage slot. The `.v1` lets a future version change the format safely.

`s=>s.d` is an **arrow function**: a short way to write `function(s){ return s.d; }`.

### Loading saved state
```js
try{const raw=localStorage.getItem(KEY);if(raw){const p=JSON.parse(raw);
  if(Array.isArray(p.sel))state.sel=p.sel;if(Array.isArray(p.done))state.done=p.done;if(p.view)state.view=p.view;}}catch(e){}
```
- `localStorage` is a small key-value store in the browser that survives reloads. It only
  stores strings, so objects are saved as **JSON** text and turned back with `JSON.parse`.
- Each field is checked (`Array.isArray`) before use. Saved data can be old or broken, and one
  bad value shouldn't crash the app.
- `try{...}catch(e){}`: some browsers block storage (private mode, file pages). Then the app
  still works, it just doesn't remember.

### Saving
```js
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(state))}catch(e){}};
```
Every change will call `save()`. This is also how the "Your ticks stay on this phone only"
promise is kept: nothing is ever sent to a server.

### Helpers
```js
const $=id=>document.getElementById(id);
const tick='<svg ...><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
const chosen=()=>S.filter(s=>state.sel.includes(s.id));
const isDone=id=>state.done.includes(id);
```
- `$('plan')` is a shortcut for `document.getElementById('plan')`.
- `tick` is the check-mark SVG as a string, reused in every list item.
- `chosen()` returns the full service objects you picked, **in the data's order**.
- `isDone('bank')` answers true or false.

## Try it

Still nothing visible. In DevTools → **Application** → **Local Storage**, you won't see the
key yet either: `save()` isn't called until the first tick (lesson 8).
