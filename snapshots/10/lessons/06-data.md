# Lesson 6: The services data model

> JavaScript begins with data: every service, its group, its stage in the plan, and its steps.

**SDLC phase: Build (data).** Before writing any behaviour, decide what the data looks like.
Every feature later reads from this one array.

## The code

### A private block
```html
<script>
{
  ...
}
</script>
```
The `{ }` around everything is a **block**. `const` and `let` inside it are private to it,
so none of the app's names leak into the global `window` and clash with anything else.

### Lookup tables
```js
const G={gov:'Government IDs',money:'Money',apps:'Accounts and chats',life:'Home and travel'};
const ST={1:'Do these first',2:'Then: email and chats',3:'Then: government records',...};
const R={u:'Urgent',i:'Important',l:'Low risk'};
```
Short codes map to display text. The data stores `g:'gov'`, and the screen shows
`G['gov']` → "Government IDs". If you want to rename a heading, you change it in one place.

### The services array
```js
const S=[
{id:'aadhaar',n:'Aadhaar',g:'gov',st:1,r:'u',d:1,how:'Aadhaar app, or an Aadhaar centre',t:'About 15 days to update',need:'...',steps:['...','...'],url:'https://uidai.gov.in/'},
...
];
```
An **array of objects**. Each object is one service:

| Key | Meaning | Example |
|-----|---------|---------|
| `id` | unique key, used in HTML ids and saved state | `'aadhaar'` |
| `n` | name shown on screen | `'Aadhaar'` |
| `g` | group in the picker (key of `G`) | `'gov'` |
| `st` | stage in the plan, 1 = do first (key of `ST`) | `1` |
| `r` | risk (key of `R`) | `'u'` |
| `d` | ticked by default? 1 = yes, 0 = no | `1` |
| `how`, `t`, `need` | how, how long, what you need | strings |
| `steps` | an array of instructions | `['Open...', 'Choose...']` |
| `url` | official site (optional: some have none) | `'https://...'` |

**Why this order matters:** `st` encodes the safety rule from the requirements. Aadhaar and
bank are stage 1 because other services verify against them. UPI is also stage 1 but after
the bank, because UPI reads your number from the bank.

Short keys (`n`, `st`) keep a 23-row list readable on one screen. In a bigger app you'd use
longer names like `name` and `stage`.

## Try it

Nothing appears on the page: data alone doesn't draw anything. To peek at it, temporarily
add `console.log(S.length, S[0]);` before the closing `}`, reload, and open the DevTools
Console (F12). You should see `23` and the Aadhaar object. Remove the line afterwards.
