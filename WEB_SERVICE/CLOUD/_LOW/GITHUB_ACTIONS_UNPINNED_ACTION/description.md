A job of this workflow runs an unpinned third-party action. Neither your organization nor GitHub wrote this action, and its version is a tag or a branch, such as `@v2` or `@main`, and not the full hash of a commit. **A tag is not a fixed version: whoever controls the action can move it to other code.** The next run of the workflow executes the new code, without any change in your repository.

This job also has something to steal: a secret, or a token that can change the repository. An action has the same rights as the other steps of its job, and it can read every secret of the job in the memory of the runner, even the ones that are given to another step. If an attacker takes over the action or the account of its author, they can:

- Steal the secrets, such as cloud credentials or registry tokens.
- Use the token to push code, to change a release or to approve a pull request, depending on its permissions.
- Change what the workflow builds, and so attack the users of your software.

In March 2025, attackers moved the tags of `tj-actions/changed-files`, an action that more than 23,000 repositories used, to a malicious commit. The new code took the secrets from the memory of the runner and wrote them in the logs of the workflows, which anyone can read in a public repository.

The following workflow gives a registry token to a job that runs an action from the tag `v2`:

```yaml
name: Release
on:
  push:
    tags: ["v*"]
permissions:
  contents: read
jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: example/publish-action@v2
        with:
          token: ${{ secrets.NPM_TOKEN }}
```
