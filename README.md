# Shankar Bandi — Developer Portfolio

Recruiter-focused static portfolio, separate from the freelance portfolio. It uses plain HTML and CSS, with no backend, trackers, analytics, paid services, or runtime dependencies. Project links point to existing repositories and the AdFit AI production URL. The website does not expose private company source code, real medical or employee data, or invented client claims. AI-assisted portfolio development and verification limits are explicitly identified.

## Preview and validate

```sh
python -m http.server 8080
# Open http://localhost:8080
python tests/check_site.py
```

Run the preview from this repository. No npm build is needed; `index.html`, `styles.css`, and `favicon.svg` are the complete site. The browser smoke check is `python tests/browser_smoke.py` if Python Playwright and Chromium are available.

## Deploy (GitHub Pages, free for the public repository)

Once the candidate content has been reviewed and the new `developer-portfolio` repository is confirmed, push these files there. In repository Settings → Pages → Build and deployment → Source, select GitHub Actions. Then open Actions → Deploy portfolio → Run workflow. The workflow validates the static files, uploads only the public website assets, and deploys with GitHub Pages. This is deliberately manual; it will not publish a draft on push. The expected project site is `https://shankar373.github.io/developer-portfolio/` only after successful deployment and actual URL verification.

The old `Shankar373/protifilo` repository and site should remain untouched.
