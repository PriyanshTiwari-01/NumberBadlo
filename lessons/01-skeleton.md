# Lesson 1: Requirements and the HTML skeleton

> Every web page starts as a skeleton: a doctype, a head with settings, and a body with content.

**SDLC phase: Planning.** Before writing code, the `README.md` lists what the app must do (the
requirements). Every later milestone is checked against that list.

## What this commit adds

- `README.md`: requirements, tech choice and the 12-step build log.
- `index.html`: the smallest working page: a title, a one-line description and a counter.

## The code, line by line

```html
<!DOCTYPE html>
```
Tells the browser "this is modern HTML5". Without it browsers fall back to an old "quirks mode"
where layout rules behave differently.

```html
<html lang="en">
```
The root element. `lang="en"` tells screen readers and translators which language the page is in.

```html
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Number Badlo</title>
</head>
```
The `<head>` holds information *about* the page, not content you see.
- `charset="utf-8"` lets the page show any character, including `₹` and curly quotes.
- `viewport` is what makes a page work on phones. Without it a phone pretends to be a
  980px-wide desktop and shrinks everything until it's tiny.
- `<title>` is the text on the browser tab and in bookmarks.

```html
<main class="wrap">
  <div class="top">
    <div>
      <h1>Number Badlo</h1>
      <p class="sub">Move your mobile number everywhere, in a safe order, ...</p>
    </div>
    <div class="read" aria-live="polite"><b id="count">0 of 0</b><span id="countLbl">moved to the new number</span></div>
  </div>
```
- `<main>` marks the page's main content. Screen-reader users can jump straight to it.
- `<h1>` is the single most important heading on the page.
- `class="..."` names are hooks for CSS later (milestone 3). They do nothing yet.
- `id="count"` is a unique name JavaScript will use to change the number (milestone 10).
- `aria-live="polite"` asks screen readers to announce this text when it changes, after
  they finish what they're currently reading.

## Why build it this way

Starting with plain HTML means the content works even with no CSS and no JavaScript. Each
later layer (style, then behaviour) improves it. This is called **progressive enhancement**.

## Try it

Open `index.html` in a browser. It looks plain (default black serif text), and that's expected.
Right-click and choose **Inspect** to see the elements you just wrote.

## Key terms

- **Element**: a tag pair like `<p>...</p>`.
- **Attribute**: extra info on a tag, like `class="sub"`.
- **Progressive enhancement**: build the basic version first, then add layers on top.
