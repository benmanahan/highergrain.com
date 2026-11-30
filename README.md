# Higher Grain website

A static website for GitHub Pages. The site is built with HTML, CSS, and small JavaScript files; it has no build step.

## Structure

```text
index.html                         Page content
preview.sh                         One-command local preview
assets/css/site.css                Layout and visual styles
assets/js/navigation.js            Mobile menu and email copy behavior
assets/js/flavors.js               Product flavor selector
assets/images/                     Logo, mascot, favicon, social preview, image sources
assets/images/flavors/             Replaceable illustrations for the four flavors
output/pdf/                        Unlinked partner PDF from an earlier site draft
scripts/build_brand_assets.py      Rebuild favicon and social preview
scripts/build_partner_one_pager.py Earlier partner PDF generator (requires the old specs table)
scripts/requirements.txt           Python packages for asset generation
```

## Preview

From this folder, run:

```sh
./preview.sh
```

The script opens the local HTML site at `http://localhost:8000/` in your browser. Press **Ctrl+C** in the terminal to stop it. If port 8000 is busy, run `./preview.sh 8001`. The preview uses Python's built-in web server; it does not need an account or external form service.

## Content to confirm before publishing

- Confirm `hello@highergrain.com` is a working inbox. The address appears in Contact.
- Review the 100% quinoa grain-base claim and mission copy against current plans.
- Classic, Honey, Cinnamon, and Cocoa currently use illustrated image placeholders. Add actual product photos to `assets/images/flavors/` when available.
- About compares raw quinoa, brown rice, yellow corn, and oats using USDA data. Those figures are not nutrition facts for the finished cereal.

To replace a flavor illustration, change that flavor card's `<img src="...">` in `index.html` to the new photo path. The large image reads from the selected card. For Classic, also change the initial `#flavor-feature-image` path so the first view uses the photo. The card and large image use `object-fit: cover`.

Contact displays the email address as plain text with a copy-email button. The site has no form service or backend.

## Rebuild generated assets

Install the optional Python dependency used to regenerate the favicon and social image:

```sh
python3 -m pip install -r scripts/requirements.txt
python3 scripts/build_brand_assets.py
```

The earlier partner PDF remains in `output/pdf/` for reference but is no longer linked from the website. Its builder reads a spec table that has since been removed from the page.

## Publish with GitHub Pages

Push this folder to a GitHub repository. Under **Settings → Pages**, choose **Deploy from a branch**, select the main branch and **/ (root)**, then save. GitHub provides HTTPS for the Pages URL. If you use `highergrain.com`, add it in Pages settings and follow GitHub's DNS instructions. Confirm the live page after deployment.

## Outreach email readiness

Before sending cold email, verify the domain's SPF, DKIM, and DMARC records with the email provider. Send a test message to Gmail and inspect **Show original** for authentication results. An email signature can use: **Ben Manahan · Founder, Higher Grain · highergrain.com · [phone]**.
