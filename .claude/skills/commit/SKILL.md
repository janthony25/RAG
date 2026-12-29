---
name: commit
description: Commit the current changes with a short message describing what the code now does.
argument-hint: "[push]"
model: claude-opus-5-5
disable-model-invocation: true
allowed-tools: Bash(git status *), Bash(git diff *), Bash(git log *), Bash(git add *), Bash(git commit *)
---

Commit the current work in this repository.

1. Run `git status --short`, `git diff HEAD` and `git log --oneline -5`. Read new untracked files too, except files that may hold secrets.
2. If nothing has changed, say so and stop.
3. Choose what to commit:
   - If files are already staged, commit only those and mention anything left out.
   - Otherwise, stage the changed files by name. Do not use `git add .` or `git add -A`.
   - Never commit `.env`, API keys or other secrets. If a change contains one, stop and warn the user.
   - If the changes cover unrelated steps, make one commit for each.
4. Write the subject line:
   - Start with a verb such as Add, Fix, Load or Update.
   - Describe what the code now does, not the filename.
   - Keep it under about 60 characters, with no full stop.
   - Examples: `Add context-grounded question answering`, `Load leave policy from PDF`, `Fix typo in responses API call`
5. Commit directly on the current branch without asking for confirmation.
6. Push only if the arguments below include `push`. Never force-push.
7. Finish with this summary, using real values from the git output. Repeat it for each commit:

   ```
   Commit:  <short hash>
   Message: <subject line>
   Files:   <files included>
   Branch:  <branch>
   Pushed:  <yes, to remote/branch | no | failed: reason>
   Model:   claude-opus-5-5
   ```

   Below it, mention any changes left uncommitted.

Arguments: $ARGUMENTS
