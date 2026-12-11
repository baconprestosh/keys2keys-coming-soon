# Keys2Keys coming soon page

The "coming soon" page shown at **https://www.keys2keys.net**. It is a single plain
HTML page with no build step, hosted for free on **GitHub Pages** from the `master` branch.

| File | What it is |
|---|---|
| `index.html` | The page's text and layout. |
| `style.css` | The page's colors, fonts and animations (same colors as the app). |
| `logo.jpg` | Smaller copy of the K2K logo from the frontend app. |
| `keys2keys-video.mp4` | Intro video, a 720p copy of `Advertisement/Keys2Keys Video.mp4` on iCloud Drive (made smaller with macOS `avconvert -p PresetAppleM4V720pHD`). |
| `video-poster.jpg` | Still from the video, shown before it plays. |
| `favicon.ico` | Browser tab icon. |
| `404.html` | Sends any unknown address back to the home page. |
| `CNAME` | Tells GitHub Pages to serve the site at `www.keys2keys.net`. Don't delete it. |

## Changing the page

Edit `index.html`, open it in a browser to check it, then commit and push to `master`.
GitHub Pages updates the live site about a minute after the push.

## Domain setup (already done once)

DNS for `keys2keys.net` is managed at **Porkbun**:

| Type | Host | Answer |
|---|---|---|
| CNAME | `www` | `baconprestosh.github.io` |
| ALIAS | *(blank)* | `baconprestosh.github.io` |

On GitHub: repo **Settings → Pages**: Source "Deploy from a branch", branch `master`,
folder `/ (root)`; custom domain `www.keys2keys.net`; **Enforce HTTPS** ticked.

## Replacing it with the real app

When the Keys2Keys app is ready to go live, point the `www` DNS record at wherever the
app is hosted instead, and turn off GitHub Pages for this repo.
