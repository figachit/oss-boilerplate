# Workflow rehearsal

Run one scenario at a time. The owner verified 1-8; for 9-11 they asked the
agent to run and check them without stopping.

| # | Scenario and steps | Expected | Outcome |
|---|--------------------|----------|---------|
| 1 | Read back settings and rulesets; push directly to `main` and `next` | settings match the script; both pushes rejected | passed 2026-12-03, verified by owner |
| 2 | Same-repo `feat:` PR into `next`, squash-merge | pr-title, branch-target, guard, lint, unit pass; full tests skipped; commit subject = PR title | passed 2026-12-03 (PR #1), verified by owner |
| 3 | PR titled `Added stuff`; PR into `main`; PR editing CHANGELOG.md | pr-title, branch-target, guard fail respectively | passed 2026-12-03 (PRs #2-#4), verified by owner |
| 4 | Add label `run-full-tests` | a job per configured OS passes, then `full-tests-result` | passed 2026-12-03 (PR #5), verified by owner |
| 5 | `gh workflow run release.yml --ref next` | pre-release `v1.0.0-alpha.1`, three `.pyz` files, version matches, `gh attestation verify` passes | passed 2026-12-03 after fix #6, verified by owner |
| 6 | PR `next` -> `main` `chore: release 1.0.0`, merge commit | `v1.0.0` with files; back-merge reminder in run summary; `next` still exists | passed 2026-12-03 (PR #9, second attempt), verified by owner |
| 7 | Back-merge; `feat:` PR into `next`; prerelease | `v1.1.0-alpha.1`; `main` still exists | passed 2026-12-03 (PRs #11, #13), verified by owner |
| 8 | `hotfix/*` PR into `main` with `fix:` commits, merge commit; back-merge | `v1.0.1` | passed 2026-12-03 (PRs #15, #16), verified by owner |
| 9 | Conflicting change on `next` and in a hotfix | resolved by following CONTRIBUTING.md "If it conflicts" | passed 2026-12-03 (PRs #18-#21, `v1.0.2`), checked by agent |
| 10 | `feat!:` PR into `next`; prerelease | `v2.0.0-alpha.1` | passed 2026-12-03 (PR #22), checked by agent; release notes garbled, see below |
| 11 | New repo from the template; run `setup-repo.sh` | scenario 1 passes there; first release run publishes nothing | passed 2026-12-03 (`oss-boilerplate-template-test`), checked by agent |

Notes: on the first day pushes and pull requests started no workflows until
Actions was enabled from the banner in the Actions tab. The first release also
met a macOS runner shortage (rerun) and an unpinned release preset (fixed in #6).
macOS and Windows release files have not been run by hand. In scenario 6 the
release PR (#8) was squash-merged by accident and released nothing; a second
`next` -> `main` PR (#9) merged with a merge commit released `v1.0.0`. `main`
now allows merge commits only. Promoting only `chore:` changes (PR #12)
released nothing, as expected. In scenario 11 the new repo ran full tests on all
three systems, because repo variables are not copied from the template.

## Fixed: stray "breaking change" lines

The release tool's commit parser treated any commit body line starting with
"breaking change" as a breaking change, in any letter case and without a colon.
Squash commits wrap long lines, so ordinary prose could release a major version.
In scenario 10 this garbled the `v2.0.0-alpha.1` notes. `release.config.cjs` now
accepts only an uppercase `BREAKING CHANGE:` at the start of a line. Confirmed
by release run 47349185575 on `next`: the squash commit of PR #24 had such a
lower-case line on purpose, and nothing was released.

## Later, with a second person's account

- [ ] Fork PR into `next`: CI waits for maintainer approval
- [ ] Fork run has a read-only token and no secrets
- [ ] The contributor cannot add `run-full-tests` or merge
- [ ] Maintainer squash-merges the fork PR
