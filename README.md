# Keys2Keys website (keys2keys.net)

The public business website shown at **https://www.keys2keys.net** (and
https://keys2keys.net, which redirects to it). Plain HTML pages with no build step, hosted
for free on **GitHub Pages** from the `master` branch. (The repository name is left over
from the site's first version; it doesn't appear on the site.)

It names **JVP Systems, LLC** as the owner and operator on every page (footer, About &
Contact, Privacy Policy, Terms of Service), which Apple's Developer Program organization
check needs. Keep that wording when changing the pages.

| Page | Address | File |
|---|---|---|
| Home: hero, Features, How It Works, Pricing, About & Contact | `/` (sections `/#features`, `/#how-it-works`, `/#pricing`, `/#contact`) | `index.html` |
| Privacy Policy | `/privacy/` | `privacy/index.html` |
| Terms of Service (summary until the attorney approves the full Terms) | `/terms/` | `terms/index.html` |

The header and footer are copied into each of the three pages. If you change a link or the
footer wording, change it in all three.

**System status:** the footer of every page, and the Customer support card on the home page,
link to the public status page https://stats.uptimerobot.com/DZrr9n8JMk (UptimeRobot, free
plan). It shows "Keys2Keys Application", "Keys2Keys Scheduling Service" and "keys2keys.net
website", never the beta site. The live app (app.keys2keys.net) links to the same page. If
the page ever gets its own address (e.g. `status.keys2keys.net`, a paid UptimeRobot plan),
change the 4 links here and `REACT_APP_STATUS_PAGE_URL` on the PRD frontend.

| File | What it is |
|---|---|
| `index.html`, `privacy/index.html`, `terms/index.html` | The pages (see above). |
| `style.css` | Colors, fonts and layout for every page (same colors as the app). |
| `key.svg` | The key icon next to "Keys2Keys" in the header (same as the app's tab icon). |
| `favicon.svg`, `favicon.ico`, `logo192.png` | Browser tab icon (and iPhone/iPad home-screen icon): the cyan key. Copies of the same files in the app's `public/` folder; if the app's icon changes, copy them over again. |
| `scripts/update-privacy-policy.py` | Copies the Privacy Policy into `privacy/index.html` (see below). |
| `logo.jpg` | Smaller copy of the K2K logo from the frontend app. |
| `keys2keys-video.mp4` | Intro video, a 720p copy of `Advertisement/Keys2Keys Video.mp4` on iCloud Drive (made smaller with macOS `avconvert -p PresetAppleM4V720pHD`). |
| `video-poster.jpg` | Still from the video, shown before it plays. |
| `404.html` | Sends any unknown address back to the home page. |
| `CNAME` | Tells GitHub Pages to serve the site at `www.keys2keys.net`. Don't delete it. |

## Changing the pages

Edit the page, check it in a browser (run `python3 -m http.server 8080` in this folder and
open http://localhost:8080, so links like `/privacy/` work), then commit and push to
`master`. GitHub Pages updates the live site about a minute after the push.

**Privacy Policy:** the text is Termly's HTML export, the same file the app uses
(`Keys2Keys-Frontend/public/legal/privacy-policy.html`). After updating that file, run
`python3 scripts/update-privacy-policy.py` here to copy it into `privacy/index.html`, and
commit both repositories.

**Terms of Service:** `terms/index.html` is a short summary that says the complete Terms are
sent on request. When the attorney approves the full Terms, replace everything inside
`<div class="legal-card">` in that file with the final text (headings as `<h2>`), remove the
"summary" note, and add them to the app as well.

## Domain setup (already done once)

DNS for `keys2keys.net` is managed at **Porkbun**:

| Type | Host | Answer |
|---|---|---|
| CNAME | `www` | `baconprestosh.github.io` |
| ALIAS | *(blank)* | `baconprestosh.github.io` |

On GitHub: repo **Settings → Pages**: Source "Deploy from a branch", branch `master`,
folder `/ (root)`; custom domain `www.keys2keys.net`; **Enforce HTTPS** ticked.

## The app

This site is the public website only. The Keys2Keys app (sign in, dashboard, billing) is
the separate Keys2Keys-Frontend project on Railway. If the app is ever moved to
keys2keys.net, keep these pages (or the same content and JVP Systems, LLC wording) there
too, since Apple checks the site's content.
