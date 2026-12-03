# Contributing

Thanks for your interest! By participating you agree to follow our
[Code of Conduct](CODE_OF_CONDUCT.md). Security issues: do not open a public
issue; see [SECURITY.md](SECURITY.md).

## Quick rules

1. Fork the repo and branch from `next`.
2. Open your pull request against `next` (the default branch).
3. Write the PR title as a Conventional Commit, e.g. `feat(app): add farewell`.
4. Keep one logical change per PR.
5. Do not change version numbers or CHANGELOG.md. Releases are automated.

## Branches

| Branch     | Purpose                                      | Who targets it            |
|------------|----------------------------------------------|---------------------------|
| `next`     | Integration branch; source of alpha builds   | All feature and fix PRs   |
| `main`     | Latest stable, released code                 | Maintainers only          |
| `hotfix/*` | Urgent fix for the current stable release    | Only when a maintainer asks |

If your PR targets `main` by mistake, a check fails; change the base to `next`.

## Development setup

Python 3, no dependencies.

```bash
python -m app       # run
scripts/lint.sh     # lint
scripts/test.sh     # test
```

## Pull request title

Every PR is squash-merged. The title becomes the commit in history, decides the
next version and appears in the release notes.

Format: `<type>(<optional scope>)<optional !>: <description>`, description
starting lowercase, no trailing period.

| Type | Use for | Release |
|------|---------|---------|
| `feat` | new user-facing feature | minor |
| `fix` | bug fix | patch |
| `perf` | performance improvement | patch |
| `revert` | reverting a change | patch |
| `docs`, `refactor`, `test`, `build`, `ci`, `chore`, `style` | everything else | none |

Breaking changes: add `!` (e.g. `feat(config)!: rename settings file`) and end
the PR description with a paragraph starting with the words "BREAKING CHANGE"
and a colon, explaining the migration.

## After you open a PR

1. A maintainer approves the first CI run for external contributors.
2. Title, lint, unit and guard checks run.
3. A maintainer may add the `run-full-tests` label for all three operating systems.
4. The PR is squash-merged into `next` and ships in the next prerelease, later in
   a stable release.

AI tools are welcome; you are responsible for every line you submit. Agents must
follow [AGENTS.md](AGENTS.md). By contributing you agree your work is licensed
under the [MIT license](LICENSE).

---

# Maintainer guide

Squash-merge topic PRs. Merge `next` -> `main` and `main` -> `next` with
**Create a merge commit**. GitHub cannot enforce this per PR.

## Releasing

- **Prerelease:** `gh workflow run release.yml --ref next` gives `X.Y.Z-alpha.N`.
- **Stable:** open a PR `next` -> `main` titled `chore: release X.Y.Z`, merge
  with a merge commit. The release runs automatically. Then back-merge.
- **Hotfix** (only after 1.0.0 exists): branch `hotfix/<topic>` from `main`, PR
  to `main` with a `fix:` title, squash-merge. Then back-merge.

Until 1.0.0 is released, everything goes to `next`.

## Back-merge

**When:** after every release or hotfix on `main`. The release run's summary
reminds you.

**Why:** the stable tag sits on `main`. Until `main` is merged into `next`,
`next` cannot see it and computes wrong versions; hotfixes are also missing there.

**How:**

```bash
gh pr create --base next --head main \
  --title "chore: back-merge main into next" --body "Back-merge after release."
gh pr merge <number> --merge      # after checks pass
```

Always **Create a merge commit**. Never squash or rebase: that drops the link to
the tag.

### If it conflicts

Do not resolve on `main`. Use a sync branch:

```bash
git fetch origin
git switch -c sync/main-to-next-$(git rev-parse --short origin/main) origin/main
git merge origin/next             # resolve conflicts, then: git commit
git push -u origin HEAD
gh pr create --base next --title "chore: back-merge main into next" \
  --body "Back-merge with conflicts resolved."
```

Merge it with a merge commit. Close the conflicting `main` -> `next` PR.

### If it was skipped or squashed

Do the back-merge now, with a merge commit, before the next prerelease. If a
squashed back-merge left nothing to compare, use the sync branch steps above.
Check the result with the next prerelease's version number.

### Future idea: automate with a GitHub App

A bot could back-merge after each release and open a PR only on conflicts:

1. Create a GitHub App with *Contents* and *Pull requests* write access.
2. Install it on the repo; store its ID as a variable and its private key as a secret.
3. Add the app to the bypass list of the `protect-next` ruleset (and teach
   `scripts/setup-repo.sh` to keep it there).
4. Replace the `back-merge-reminder` job in `release.yml` with a job that uses
   `actions/create-github-app-token` and pushes the merge.
