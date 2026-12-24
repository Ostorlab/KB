Each job of a workflow receives a token, `GITHUB_TOKEN`, to work with the repository. Here, `permissions: write-all` gives it **every permission**: the code, the releases, the packages, the deployments, the pull requests and the others.

All the steps of the job can use this token, and also the actions of other authors and the dependencies that the job installs. If one of them is compromised, the attacker can push code, change a release or publish a package in the name of the repository.

A job usually needs one or two permissions.

The following workflow gives them all to a job that only runs tests:

```yaml
name: Test
on: push
permissions: write-all
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npm test
```
