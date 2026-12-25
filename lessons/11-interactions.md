# Lesson 11: Tabs, start over and copy checklist

> The app is feature-complete: tabs switch views, and every button works.

**SDLC phase: Build (features), then testing.** After this commit, `index.html` behaves exactly
like the finished app. Use the checklist at the end to test it.

## The code

### Switching views
```js
function setView(v){
  state.view=v;save();
  $('viewPick').hidden=v!=='pick';$('viewPlan').hidden=v!=='plan';
  $('tabPick').setAttribute('aria-selected',v==='pick');$('tabPlan').setAttribute('aria-selected',v==='plan');
  if(v==='plan')drawPlan();
}
```
- The `hidden` property hides an element completely (like `display:none`).
- Updating `aria-selected` also restyles the tab, because the CSS from lesson 4 selects on it.
- The plan is redrawn on entry, since your picks may have changed on the other tab.
- In the HTML, `<section id="viewPick">` now starts with `hidden`, so it doesn't flash on load.

### One function to draw everything
```js
function render(){drawGroups();drawPlan();drawGauge();setView(state.view);}
```
`render();` at the bottom replaces the temporary start-up lines from lessons 8 to 10.

### Buttons
```js
$('tabPick').onclick=()=>setView('pick');
$('tabPlan').onclick=()=>setView('plan');
$('goPlan').onclick=()=>{setView('plan');$('tabPlan').focus();};
$('all').onclick=()=>{state.sel=S.map(s=>s.id);save();drawGroups();drawGauge();};
$('none').onclick=()=>{state.sel=[];state.done=[];save();drawGroups();drawGauge();};
$('reset').onclick=()=>{state={sel:S.filter(s=>s.d).map(s=>s.id),done:[],view:'pick'};save();render();$('toast').textContent='Started over.';};
```
- `onclick=` sets one handler, which is fine for a button that only needs one.
- "Show my plan" moves focus to the Plan tab, so keyboard users land where the new content is.
- Each handler follows the same pattern as everywhere else: **change state → save → redraw**.

### Copy to clipboard
```js
$('copy').onclick=()=>{
  const list=[...chosen()].sort((a,b)=>a.st-b.st);
  const txt='Number Badlo checklist\n'+list.map((s,i)=>`${isDone(s.id)?'[x]':'[ ]'} ${i+1}. ${s.n}`).join('\n')+'\n[ ] Last: let the old SIM go';
  const ok=()=>{$('toast').textContent='Copied.'},no=()=>{$('toast').textContent='Copy is blocked here...'};
  try{navigator.clipboard.writeText(txt).then(ok,no)}catch(e){no()}
};
```
- Builds plain text like `[x] 1. Aadhaar`, with `\n` for new lines.
- `navigator.clipboard.writeText` returns a **Promise**: `.then(ok,no)` runs `ok` on success
  and `no` on failure. The `try` covers browsers where `clipboard` doesn't exist at all.

## Test checklist

- [ ] First visit shows the plan with the default services.
- [ ] Tabs switch views, and the Tab key plus Enter works.
- [ ] Tick all / Clear update the picker and the counter.
- [ ] Ticking in the plan moves the gauge, and a reload keeps everything.
- [ ] Start over resets and shows "Started over."
- [ ] Copy pastes a readable list into a notes app.
- [ ] Works at phone width and in dark mode.
