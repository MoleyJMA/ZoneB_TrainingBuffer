# Zone B Simulation (PWA)

A full-screen, installable, offline-capable version of the Zone B shift simulation.

## Put it on GitHub Pages
1. Create a GitHub repository and upload everything in this folder
   (the `docs/` folder must be included).
2. In the repo go to **Settings > Pages**.
3. Under **Build and deployment**, set **Source** to *Deploy from a branch*,
   choose branch **main** and folder **/docs**, then **Save**.
4. After a minute your site is live at `https://<your-username>.github.io/<repo-name>/`
   (GitHub provides HTTPS automatically, which installing a PWA requires).

## Install it full screen
- **Chrome / Edge (desktop or Android):** open the site and click the install icon
  in the address bar (or menu > Install app). It opens with no browser bars.
- **iPhone / iPad (Safari):** Share > Add to Home Screen. (iOS opens it
  standalone, without the browser bars, but cannot hide the status bar.)
- Leave fullscreen on desktop with F11.

## Changing settings
Edit `config_instructor_page_bffr.py` (errors, programs, timings, maintenance tasks),
then rebuild the site and push:

    pip install jinja2
    python build_static.py
    git add . && git commit -m "Update config" && git push

If an old version sticks after you redeploy, bump `CACHE_VERSION` in `static/sw.js`
and rebuild.

## Running locally with Flask (optional)
    pip install -r requirements.txt
    python app_instructor_page_bffr.py
