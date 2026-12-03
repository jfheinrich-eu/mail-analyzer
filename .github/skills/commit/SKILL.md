---
name: commit
description: "Prepare reviewed atomic Conventional Commit groups, commit only groups explicitly approved by the user, and optionally push or create a pull request."
argument-hint: "[push] [create-pr]"
disable-model-invocation: true
---
# Commit Workflow

Prepare and create reviewed atomic commits for the current repository. Follow all repository instructions. Do not edit project files while running this workflow.

## Arguments

- No argument: create approved commits only; do not push or create a pull request.
- `push`: after all approved commit groups have been committed successfully, push the current branch to its configured upstream/push remote.
- `create-pr`: implies `push`; after a successful push, follow `.github/skills/create-pr/SKILL.md` to create and verify a pull request.
- `push create-pr` is equivalent to `create-pr`. Treat these explicit arguments as authorization for the requested push. If the target remote or branch cannot be resolved unambiguously, ask before pushing. Never force-push.
- Stop and clarify if any other argument is supplied.
- If no commit group is approved and committed during this run, do not push or create a pull request.

## Safety

- Resolve the repository root and verify the current branch and Git state before proceeding.
- Stop if a merge, rebase, cherry-pick, revert, or bisect is in progress, or if `HEAD` is detached.
- Never discard changes, stash, amend, rebase, reset, clean, or force-push.
- Do not push unless `push` or `create-pr` was explicitly supplied.
- Preserve existing staging. Do not stage broadly with `git add .` or `git add -A`.
- Do not expose secrets or mailbox data. Stop before staging any credentials, tokens, personal data, generated output, or suspicious binaries.
- Do not edit project files as part of this commit workflow.
- Do not commit a group until the user approves its exact file list and complete commit message.

## Select and group

1. Inspect `git status --porcelain=v1 -z --untracked-files=all`, `git diff`, and `git diff --cached`. Confirm the branch is attached and no prohibited Git operation is active.
2. Before grouping or staging, inventory every untracked path reported by Git. Show the user the complete path list and ask them to choose `Alle` (all safe untracked files) or specify exact paths. Do not proceed with grouping until they choose. If there are no untracked files, continue without this question.
3. Read the selected untracked files completely and inspect the diffs of changed, staged, and deleted tracked files. Check for secrets, mailbox/personal data, generated output, and suspicious binaries. Never stage unsafe files; if safety is uncertain, stop and ask.
4. Build the candidate set from all modified/deleted tracked files, user-selected safe untracked files, and existing staged files. Leave unselected untracked files untouched. If files are already staged, preserve them as one indivisible group; do not unstage them unless the user explicitly authorizes that operation.
5. Propose coherent atomic groups. Assign every candidate path to exactly one group; never split a file by hunk. Keep pre-staged files together as their own group. If one path has both staged and unstaged changes, treat the whole file as one path and show both diffs.
6. For every group, show its purpose, exact paths, risk, relevant checks, and the complete English Conventional Commit message (subject and body, if any). Ask the user to approve or reject each group individually. Do not stage a group before its approval.
7. Rejected groups are not committed; leave their changes in place and do not silently include them in another group. Continue to ask about the remaining proposed groups.

## Commit and verify

- Process only approved groups, one group per commit. Commit the existing staged group first when present; then stage each approved group using only its exact paths. This preserves unrelated staging and keeps groups separate.
- Before every commit, compare the complete staged path list with that group's approved paths and inspect its complete staged diff. Do not proceed if paths differ or unrelated staged content is present.
- Run `git diff --cached --check` and relevant focused checks for each group. Do not bypass hooks. On a failed check or hook, keep all current state, stop the sequence, and report which groups have and have not been committed.
- For Python pytest checks, prefer `python -m pytest ...` over the bare `pytest` executable. A bare `pytest` can resolve to a different interpreter or virtual environment and produce misleading collection/import failures.
- After each successful commit, verify its hash, subject, changed paths, and remaining staged/worktree state. Rejected and unselected files must remain uncommitted.
- After all approved groups are committed, report every commit and the remaining worktree state.

## Optional push and pull request

- With `push`, push only after all approved groups in this run committed successfully. Use the branch's configured upstream/push remote; if none or ambiguous, ask the user to select one. Never push rejected or unselected files, and never force-push.
- With `create-pr`, first apply the `create-pr` skill's preflight to the committed range. If rejected/unselected local changes remain, stop before pushing or creating the PR and ask whether to proceed with the committed scope; never stage, commit, stash, discard, or silently omit those changes.
- If the `create-pr` preflight is clear, push the current branch, then follow `.github/skills/create-pr/SKILL.md` to check for duplicates, create the PR using the repository template, and verify its URL, title, head, base, checks, and remaining review steps.
- If the push or PR creation fails, preserve the commits and worktree state and report the failure. Do not retry with force-push or silently change remotes/branches.
