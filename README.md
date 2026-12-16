# TISA Security – Landing Page (Tomar Protection Services Private Limited)

Static site (no build step on Vercel). Pages: `/`, `/privacy-policy`, `/terms-of-service`.

## Edit content
Change the CONFIG block in `scripts/build.py` (legal name, address, phone, email), then:

    python3 scripts/build.py

Commit the regenerated `.html` files.

## Logo / hero image
Drop `logo.png` into `assets/` (local copy is used first; falls back to the live site's logo).

## Deploy
1. `git init && git add . && git commit -m "Initial landing page"` and push to GitHub.
2. Vercel -> Add New Project -> import the repo. Framework Preset: **Other**. Build command: empty. Output directory: `.` (root).
3. Add your custom domain under Project -> Settings -> Domains.
