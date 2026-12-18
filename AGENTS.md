# AGENTS.md

Instructions for anyone changing this repo: AI coding agents and people.
Read this before you branch, commit, or promote.

## What this repo is

The public marketing site for Heirloom, served at https://heirloomhealth.com.
It is an MVP: one static page (`index.html`, `styles.css`, `main.js`,
`assets/`) with no build step. The product app is a separate project and is
not in this repo.

This repo is **public**. Never commit secrets, API keys, tokens, passwords,
personal data, private repo names, internal URLs, or anything you would not
post on the open web. That includes commit messages, pull request text and
comments in code.

## Branches and the promotion path

```
feature branch ──PR──▶ develop ──promote──▶ staging ──promote──▶ main (live)
```

| Branch    | Role |
|-----------|------|
| `develop` | Integration branch. Every change starts here. |
| `staging` | Release candidate. Reviewed locally before it goes live. Not deployed. |
| `main`    | Production. GitHub Pages publishes it to heirloomhealth.com within a minute or two of any change. |

Rules:

1. **Branch from `develop`.** Name it for the change, e.g. `fix-hero-spacing`.
2. **Merge back into `develop` through a pull request** once CI is green.
3. **Never commit or push directly to `staging` or `main`.** They only move
   forward by fast-forward promotion, so history stays linear:
   `main` is always an ancestor of `staging`, and `staging` of `develop`.
   A direct push breaks that and blocks the next promotion.
4. **Promote in order**, develop → staging → main, using the workflows below.
   Never skip staging.
5. If a promotion refuses because a branch has diverged, stop and ask the
   person you are working with. Do not force-push or rewrite history.

## Issues

Work is tracked in GitHub issues. File new ones with the templates in
`.github/ISSUE_TEMPLATE/`: **Bug report** (labelled `bug`) or **Feature or
design change** (labelled `enhancement`).

When you work an issue:

- Branch from `develop` and mention the issue in the pull request
  ("Part of #12").
- Use the issue's **Done when** list as your acceptance checks, and show them
  in the local demo.
- `Closes #12` in a pull request does nothing here, because pull requests
  merge into `develop`, not the default branch (`main`). Close the issue by
  hand once the change is live on heirloomhealth.com, with a comment naming
  the commit that shipped it.
- Issues are public. Never paste personal details, waitlist data,
  passwords or keys into them.

## Demo before production (required for agents)

Before promoting anything to production, an agent must show the change to
the user running locally and get their explicit OK:

1. Check out the branch being released (`git switch staging`).
2. Start the preview: `sh scripts/serve.sh` (http://localhost:8000).
3. Open each changed page or section for the user, on desktop and mobile
   widths, and point out what changed.
4. Promote `staging` → `main` only after the user says it looks right.

Do not treat a green CI run as approval to go live. Promoting to `main`
changes the public site.

## Workflows (`.github/workflows/`)

| Workflow | Trigger | What it does |
|----------|---------|--------------|
| `ci.yml` (CI) | Push to `develop`; pull requests into `develop`, `staging`, `main` | HTML validity, CSS and JS lint, broken-link check, workflow lint. Lighthouse runs as a non-blocking report. **CI Required** is the single pass/fail. |
| `promote-staging.yml` (Promote develop to staging) | Manual, Actions tab | Fast-forwards `staging` to `develop` if that commit's CI Required check passed. |
| `promote-main.yml` (Promote staging to production) | Manual, Actions tab | Fast-forwards `main` to `staging` if CI passed, then waits until heirloomhealth.com serves the new commit. |
| `promote.yml` | Called by the two above | Shared promotion logic. |

From the command line:

```sh
gh workflow run promote-staging.yml
gh workflow run promote-main.yml -f reason="what is going live"
```

**Fallback:** the promote workflows have successfully promoted releases that
change `.github/workflows/`. If GitHub ever refuses one (the run's error says
the workflow token may not touch workflow files), promote by hand with
fast-forward pushes, in order, after CI is green on `develop`:

```sh
git push origin develop:staging
git push origin staging:main
```

## Checks you can run locally

The preview needs only Python 3. The linters need Node:

```sh
npm install
npm run lint
```

Existing style findings in the page are reported as warnings, not failures.
Don't add new ones; fix them when you touch the code nearby.

## Search and agent metadata

The site ships the basics for search engines and AI agents:

- `<head>` in `index.html`: description, canonical URL, Open Graph and
  Twitter preview tags (image: `assets/og-image.jpg`, 1200x630), favicon,
  and a JSON-LD block (Organization, WebSite, WebPage, Service).
- `robots.txt`, `sitemap.xml`, and `llms.txt` (a plain-language summary
  for AI agents, per https://llmstxt.org).

Keep them true to the page. When you change what the page says, update the
description, JSON-LD and `llms.txt` to match, and bump `<lastmod>` in
`sitemap.xml`. Add any new public page to the sitemap. Do not add review or
rating markup for testimonials, and do not state prices, service areas or
launch dates that the page does not publish. CI runs
`scripts/check_site_meta.py` to confirm the JSON-LD and sitemap parse and
that every absolute heirloomhealth.com link points at a real file.

## Conventions

- Plain HTML, CSS and JS. Don't add a framework or build step without asking.
- Keep assets in `assets/` and reference them with relative paths.
- Tooling files (`package.json`, `scripts/`, these docs) are excluded from the
  published site in `_config.yml`. Add any new tooling file there too.
- The `CNAME` file sets the custom domain. Do not edit or delete it.
