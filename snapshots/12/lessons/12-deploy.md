# Lesson 12: Search metadata and GitHub Pages deploy

> The app goes live: a page description for search, and a workflow that publishes every push to GitHub Pages.

**SDLC phase: Deployment.** Code on your laptop helps nobody else. This commit automates
shipping it.

## What this commit adds

- One `<meta>` line in `index.html`'s `<head>`.
- `.github/workflows/pages.yml`: a GitHub Actions workflow.
- A "Deployment" section in `README.md`.

## The code

### Page description
```html
<meta name="claude:search" content="A step-by-step checklist for moving a mobile number ...">
```
A plain-language summary of what the page is and does, so search tools can find it from the
words people actually type ("SIM change tracker"). For Google results you'd also add
`<meta name="description" content="...">`, with the same idea.

### The workflow, line by line
```yaml
on:
  push:
    branches: [main]
  workflow_dispatch:
```
Runs on every push to `main`, and from a "Run workflow" button (`workflow_dispatch`).

```yaml
permissions:
  contents: read
  pages: write
  id-token: write
```
**Least privilege**: the job can read code and publish Pages, nothing else. `id-token`
lets it prove to Pages who it is without a stored password.

```yaml
concurrency:
  group: pages
  cancel-in-progress: true
```
If you push twice quickly, the older deploy is cancelled so the newest one wins.

```yaml
    steps:
      - uses: actions/checkout@v4            # download the repo onto the runner
      - uses: actions/configure-pages@v5     # get Pages settings
      - uses: actions/upload-pages-artifact@v3
        with:
          path: .                            # publish the whole folder as-is
      - id: deployment
        uses: actions/deploy-pages@v4        # put it live
```
There's no build step, because the app is one static HTML file. A React or Vite project would
add `npm ci` and `npm run build` here and upload `dist/` instead.

## One-time setup on GitHub

1. Repo → **Settings → Pages → Build and deployment → Source: GitHub Actions**.
2. Open the **Actions** tab and watch "Deploy to GitHub Pages" run.
3. Your site: `https://<username>.github.io/<repo-name>/`.

## What you've built, in one picture

```
Planning     1  requirements + skeleton
Design       2  structure   3  tokens
Build UI     4  components  5  controls
Build data   6  data model  7  state + storage
Features     8  picker      9  plan   10  gauge   11  interactions
Deploy      12  CI/CD to GitHub Pages
```

## Where to go next

- Add a `<meta name="description">` and an Open Graph image for nicer link previews.
- Split the CSS and JS into their own files and see what changes.
- Add an automated test (for example Playwright) as a second job in the workflow.
