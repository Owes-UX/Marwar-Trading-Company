# Marwar Trading Company — website

A static website (plain HTML and CSS, no build step) for Marwar Trading Company,
Jodhpur. It is ready to host on GitHub Pages.

## Files

| File | What it is |
|------|------------|
| `index.html` | Home |
| `parts.html` | Parts catalogue |
| `about.html` | About the firm |
| `contact.html` | Contact details and enquiry form |
| `privacy.html` | Privacy policy |
| `terms.html` | Terms and conditions |
| `styles.css` | All styling (shared by every page) |
| `script.js` | Mobile menu toggle |
| `favicon.svg` | Browser tab icon (the "M" tile) |
| `apple-touch-icon.png` | Icon for iPhone/iPad home screen |

All links are relative, so the site works both at `username.github.io/repo-name/`
and later on your own domain.

## Put it live on GitHub Pages

You said you already created a repo and will clone it. Once the files are inside
your cloned folder:

```
git add .                 # stages every new/changed file for the next commit
git commit -m "Add company website"   # saves a snapshot with a message
git push                  # uploads the commit to GitHub
```

Then on GitHub: open the repo, go to **Settings > Pages**, set **Source** to
**Deploy from a branch**, pick the `main` branch and the `/root` folder, and
Save. After a minute your site is live at `https://<your-username>.github.io/<repo-name>/`.

The repo must be **Public** for Pages to work on a free account. The published
page is public even if the repo were private, so nothing private is in these
files (no bank details, no QR code, no certificates).

## Before you launch publicly — checklist

1. **Enquiry form.** GitHub cannot send email by itself, so the form on
   `contact.html` is wired to a free service called Formspree. Create a free
   account at formspree.io, make a form that delivers to
   `marwartradingcompany@aol.com`, copy its form ID, and in `contact.html`
   replace `YOUR_FORM_ID` in this line:
   `action="https://formspree.io/f/YOUR_FORM_ID"`.
   Until you do this, the form will not send, but the WhatsApp, call and email
   buttons work right away.

2. **Custom domain.** Buy the domain, add it under **Settings > Pages > Custom
   domain**, set the DNS records your registrar asks for, and tick **Enforce
   HTTPS**. Keep the `CNAME` file that GitHub creates.

3. **Turn on search listing.** Every page currently has
   `<meta name="robots" content="noindex">`, which keeps it off Google while it
   is a preview. Remove that line from all six pages when you are ready to be
   found.

4. **Email on the domain.** When the domain email (for example
   `info@yourdomain`) is ready, replace `marwartradingcompany@aol.com`
   across the pages.

5. **Legal review.** `privacy.html` and `terms.html` are plain-language drafts
   based on how the business works. Have an accountant or lawyer review them
   before relying on them.

6. **Hindi check.** Ask a staff member to confirm the Hindi name
   मारवाड़ ट्रेडिंग कम्पनी in the footer reads correctly.

7. **Logo files (optional).** The header name and favicon are built in code. If
   you want the final vector logo set, ask and I will export proper SVG and PNG
   files to drop in.

8. **Photos (optional).** When you have daylight photos of the shop and stock,
   they can be added to the Home and About pages.
