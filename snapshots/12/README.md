# Number Badlo

A step-by-step checklist for moving your mobile number to a new one across Indian services
(Aadhaar, bank, UPI, EPFO, driving licence, everyday apps), in a safe order.

## Requirements

- Tick the services linked to your old number.
- Get a plan in a safe order: Aadhaar and bank first, then email and chats, government records, money, apps, home.
- Tick each service off as you update it, and watch a gauge move from "Old number" to "New number".
- Never ask for an OTP, password or Aadhaar number. Ticks stay in the browser only (localStorage).
- Works on a phone, in light and dark mode, with a keyboard and a screen reader.

## Tech

One file, `index.html`: HTML, CSS and plain JavaScript. No framework, no build step, no server.

## Build log

The app is built in 12 milestones. Each one has a lesson in [`lessons/`](lessons/).

| # | Phase | Milestone |
|---|-------|-----------|
| 1 | Planning | Requirements and HTML skeleton |
| 2 | Design | Page structure in semantic HTML |
| 3 | Design | Design tokens, fonts and page layout |
| 4 | Build: UI | Gauge, safety note, tabs and panels |
| 5 | Build: UI | Chips, buttons, plan list and responsive rules |
| 6 | Build: data | The services data model |
| 7 | Build: logic | App state saved in localStorage |
| 8 | Build: features | Step 1 view: pick what you use |
| 9 | Build: features | Step 2 view: the ordered plan |
| 10 | Build: features | Live progress gauge and next-up line |
| 11 | Build: features | Tabs, start over and copy checklist |
| 12 | Deployment | Search metadata and GitHub Pages deploy |

## Run it locally

Open `index.html` in a browser. That's it.

## Deployment

Every push to `main` publishes the site with GitHub Pages, using
[`.github/workflows/pages.yml`](.github/workflows/pages.yml).

One-time setup on GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
The site then lives at `https://<your-username>.github.io/<repo-name>/`.
