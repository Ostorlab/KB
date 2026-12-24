Use the event `pull_request` to build and to test the code of a pull request. It needs no secret and no other change:

```yaml
name: Test
on:
  pull_request:
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npm test
```

- When a step needs a secret, for example to write a comment, **put it in a second workflow**. The first one runs the code without secrets and saves its result as an artifact. The second one starts on `workflow_run` and reads the result as data. The attacker controls the content of the artifact: never execute it, never write it in `GITHUB_ENV` or in a script, and extract it in a new empty directory.
- When the tests of a fork really need a secret, protect the job with an environment that asks for the approval of a maintainer. The maintainer must read the code before each approval.
- Remove `allow-unsafe-pr-checkout`, and use a current version of `actions/checkout`.
- Do not count on a condition such as a label or a comment alone. The author can push new code between the check and the run, so also fix the commit that was reviewed.
- In a public repository, keep the default event policy of GitHub Actions, which blocks `pull_request_target`. In a private repository there is no default, so create the same policy if you accept pull requests from forks.
- Look at the past runs of the workflow. If a pull request that you do not know was executed, replace the secrets of the repository.
