Give the text to the script through **an environment variable**. The shell then reads it as data, and never as code:

```yaml
name: Triage
on:
  issues:
    types: [opened]
permissions:
  issues: read
jobs:
  log:
    runs-on: ubuntu-latest
    steps:
      - env:
          TITLE: ${{ github.event.issue.title }}
        run: echo "New issue $TITLE"
```

- Read the variable with the syntax of the shell, `"$TITLE"`, and keep the quotes. The syntax `${{ env.TITLE }}` has the same problem as before.
- In `actions/github-script`, read the values from `context.payload` or `process.env`, and do not put an expression in the script.
- In an action of your own, do the same with its inputs: a workflow can give them a text that an attacker chose.
- Give the token only the permissions that the job needs with `permissions`, so that a mistake costs less.
- If the repository is public, look at the past runs of the workflow for strange titles, comments or branch names. When you find one, replace the secrets of the workflow.
