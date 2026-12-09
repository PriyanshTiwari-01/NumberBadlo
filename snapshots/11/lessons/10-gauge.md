# Lesson 10: Live progress gauge and next-up line

> The header comes alive: a counter, a segmented scale with a sliding pointer, and "Next up: ...".

**SDLC phase: Build (features).** One function turns state into three pieces of feedback.

## The code

### Counting
```js
function drawGauge(){
  const list=chosen(),n=list.length,d=list.filter(s=>isDone(s.id)).length;
  $('count').textContent=n&&d===n?'All moved':`${d} of ${n}`;
  $('countLbl').textContent=n&&d===n?'safe to let the old number go':'moved to the new number';
```
- `n` = services you use, `d` = how many are done.
- `n&&d===n` is "there is at least one, and all are done". Without the `n&&`, an empty list
  (0 of 0) would wrongly say "All moved".
- `textContent` (not `innerHTML`) is used for plain text: safer and faster.

Because `#count` has `aria-live="polite"` (lesson 1), screen readers announce "3 of 12" each
time it changes.

### The scale
```js
  const order=[...list].sort((a,b)=>(isDone(b.id)-isDone(a.id))||(a.st-b.st));
  $('scale').innerHTML=order.map(s=>`<div class="seg${isDone(s.id)?' on':''}"></div>`).join('')
    +`<div class="ptr" style="left:${n?d/n*100:0}%"></div>`;
```
- `[...list]` copies the array first, because `.sort` changes the array it's called on.
- The sort puts done items first, so the dark segments fill from the left like a progress bar.
  `true - false` is `1` in JavaScript, and `||` falls back to stage order when both are equal.
- The pointer's `left` is `d/n*100` percent: 3 of 12 → 25%. The CSS `transition` from lesson 4
  slides it there.

### Next up
```js
  const nx=[...list].sort((a,b)=>a.st-b.st).find(s=>!isDone(s.id));
  $('next').innerHTML=!n?'Start by ticking what you use.':nx?`Next up: <b></b> (${R[nx.r].toLowerCase()})`:'Every service is on your new number.';
  if(nx)$('next').querySelector('b').textContent=nx.n;
}
```
- `.find` returns the first unfinished service in stage order.
- The name is put in with `textContent`, not inside the HTML string. It's a habit that prevents
  HTML injection if names ever come from user input.

### Wiring it in
The two listeners from lessons 8 and 9 now also call `drawGauge()` after saving, and the
start-up line becomes `drawGroups();drawPlan();drawGauge();`.

## Try it

Tick items in the plan and watch the pointer slide and the counter change. Tick the last one:
the header says "All moved".
