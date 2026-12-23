# heirloomhealth.com

The marketing site for Heirloom: plain HTML, CSS and JS (`index.html`,
`styles.css`, `main.js`, `assets/`). GitHub Pages publishes the `main`
branch to https://heirloomhealth.com.

The product app is a separate project and is not in this repo.

This repo is public: don't commit secrets or private information.
Contributors and AI agents: read [AGENTS.md](AGENTS.md) first.

## Branches

| Branch    | What it is                                  |
|-----------|---------------------------------------------|
| `develop` | The next release. Open pull requests here. Not deployed; preview it locally. |
| `main`    | Live. Whatever is here is on heirloomhealth.com within a minute or two. |

Work flows one way: feature branch → `develop` → `main`.
Don't push straight to `main`; the promote workflow only fast-forwards, so a
direct push blocks the next promotion.

## Reporting bugs and requesting changes

Open an issue and pick **Bug report** or **Feature or design change**. The
repo is public, so leave out personal details, passwords and keys.

## Making a change

1. Branch from `develop`, make the change, open a pull request into `develop`.
2. CI runs (see below). Merge when it is green.
3. Preview `develop` locally (below) and check it. Agents must demo it to
   the person they're working with and get an OK before step 4.
4. Actions tab > **Promote develop to production** > Run workflow. It waits
   until heirloomhealth.com is serving the new commit.

The promotion refuses a commit whose **CI Required** check is not green.
If GitHub ever refuses it because it touches `.github/workflows/`, the run
says so; push it by hand instead: `git fetch origin`, then
`git push origin origin/develop:main`.

## Preview locally

Needs only Python 3:

```sh
git switch develop        # or your branch
sh scripts/serve.sh       # http://localhost:8000
```

## CI

`.github/workflows/ci.yml` runs on pushes to `develop` and on every pull request:

- **HTML validity** (html-validate), **CSS lint** (stylelint), **JS lint** (eslint)
- **Broken links**: every link and asset reference in `index.html` (lychee)
- **Site metadata**: JSON-LD, sitemap, robots.txt and llms.txt are valid and
  point at real files (`scripts/check_site_meta.py`)
- **Workflow checks** (actionlint)
- **Lighthouse report**: performance, accessibility, SEO scores. Report only;
  it never blocks.

**CI Required** is the single pass/fail the promote workflows read.
Run the linters yourself with `npm install && npm run lint`.
