The setting `permissions: write-all` gives **every permission on the repository** to the jobs of this workflow. Each job receives a token, `GITHUB_TOKEN`, and this token can change the code and the releases (`contents`), the packages, the deployments, the pages, the issues and the pull requests.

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
