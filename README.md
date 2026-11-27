# Baroda Sports Arena website

A multipage static website (no build step, no backend). Pages: Home, Sports, Gallery, Play (penalty game), Contact, and a 404 page.

## Publish on GitHub Pages
1. Create a new GitHub repository (for example `baroda-sports-arena`).
2. Upload everything in this folder to the repository root (keep the `assets` folder and the `.nojekyll` file).
3. In the repository go to Settings, then Pages. Under "Build and deployment" choose "Deploy from a branch", pick `main` and `/ (root)`, then Save.
4. After a minute the site is live at `https://YOUR-USERNAME.github.io/baroda-sports-arena/`.

## Custom domain
In Settings, then Pages, enter the client's domain under "Custom domain". At the domain registrar add the DNS records GitHub shows (an A record or a CNAME). Tick "Enforce HTTPS" once it is available.

## Publish on Vercel or Netlify instead
Import the repository (or drag the folder in). Framework preset: "Other". No build command, output directory is the root.

## Edit content
- WhatsApp number: search for `917069636369` in `build.py` and `assets/js/main.js`, replace it, then run `python3 build.py`.
- Sports, descriptions and photos: edit the `SPORTS` and `GALLERY` lists at the top of `build.py`, then run `python3 build.py` to regenerate the pages.
- Photos: add images to `assets/img/` (JPG, about 1500 px wide).
- Google Maps link: change `MAPS` in `build.py`.

## Notes
- The intro animation plays once per browser session when the visitor lands on the home page. Add `?nointro` to the home URL to skip it while editing.
- Fonts load from Google Fonts. Everything else is local.
