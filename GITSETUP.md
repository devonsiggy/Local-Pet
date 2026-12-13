# Setting up git to push to github

First, try:

```bash
git remote -v
```

If it's already setup, don't bother with anything. You can push already. Otherwise:

```bash
git remote add origin https://github.com/devonsiggy/Local-Pet/
git remote -v
git push -u origin main
```

If you're logged onto the correct account, it should work as is.
