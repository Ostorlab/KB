GitHub protects the workflows that start on `pull_request`: when the pull request comes from a fork, the job receives no secret and a token that can only read. The events `pull_request_target`, `workflow_run` and `issue_comment` are different. They run **with the secrets of the repository and with a token that can write**, because they are expected to run only the code of the main branch.

This workflow uses one of these events, gets the code of the pull request, and then executes it. To build or to test code is to execute it: `npm install`, `make` or `pytest` run scripts and configuration files that the author of the pull request controls.

An attacker only has to open a pull request, or to comment on it. Nobody has to approve or to merge it. The attacker can then:

- Steal the secrets of the job.
- Use the token to push code to the repository, or to publish a release.
- Reach the network of the company, when the job runs on a self-hosted runner.

This problem is known as a "pwn request".

Recent versions of `actions/checkout` refuse the code of a fork in two of these events. The protection does not apply when `allow-unsafe-pr-checkout` is set, when an older version is used, or when the code is obtained with `git` or `gh`.

The following workflow tests each pull request with the secrets of the repository:

```yaml
name: Test
on:
  pull_request_target:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          ref: ${{ github.event.pull_request.head.sha }}
          allow-unsafe-pr-checkout: true
      - run: npm ci && npm test
        env:
          NPM_TOKEN: ${{ secrets.NPM_TOKEN }}
```
