# PR Accounting and Tax website

Static site for https://praccountingtristate.com (PR Accounting and Tax, a DBA of L and L Sales and Service LLC), Burlington, Kentucky.

- Source: `src/` (`config.py` = site-wide settings, `pages.py` = page content, `posts/*.md` = blog, `build.py` = builder)
- Build: `python3 src/build.py` -> writes `dist/` (also committed so the site can be published without a build)
- Hosting: Render Static Site (free), build command `python3 src/build.py`, publish directory `dist`
- Contact form: posts to FormSubmit (https://formsubmit.co) and forwards to the firm's inbox; redirects to `/thanks.html`
- DNS: Cloudflare (registrar + DNS); see `render.yaml` for the service definition
