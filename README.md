# hannabeshoy.github.io

Source of my portfolio site: **[hannabeshoy.github.io](https://hannabeshoy.github.io/)**.

The page is built by `tools/build_site.py` and deployed by GitHub Actions (`.github/workflows/pages.yml`) on every push and once a day. Each build reads my public repositories from the GitHub API, so the site stays in step with GitHub:

- the project count is the number of public project repositories;
- each card shows when the repository was last updated and whether its CI passes;
- a new public repository appears automatically under "Latest projects" (title from the name, text from the repository description);
- a repository topic starting with `status-` sets the status label, for example `status-tested-on-the-board`;
- a repository made private or deleted disappears from the page.

Titles, texts and the grouping into areas are written by hand in `tools/build_site.py`.
