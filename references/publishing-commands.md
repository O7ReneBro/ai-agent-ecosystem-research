---
name: publishing-commands
description: "Exact GitHub publish command sequence for research deliverables."
version: 0.1.0
author: Renel (renel), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [github, publish, skills, research, pipeline]
---

# Publishing to GitHub — exact command sequence

## Repo + push (fresh repo)

```bash
gh repo create <name> --public
git remote add origin https://github.com/<owner>/<repo>.git
git add -A
git commit -m "<message>"
git push -u origin main
```

## Verify

```bash
gh repo view <owner>/<repo>
gh api repos/<owner>/<repo>/contents/
git ls-remote https://github.com/<owner>/<repo>   # 404 = token accepted, 401 = denied
```

## Already authenticated?

```bash
gh auth status   # Logged in, Active account: true, Git operations protocol: https
```

## Notes

- Native git needs `C:\Users\...` (or `C:/Users/...`) paths — MSYS `/c/...`
  translation is disabled here, so plain `/c/Users/...` fails for native tools.
- Never echo an OAuth access token or password; pipe it straight into `gh`.
