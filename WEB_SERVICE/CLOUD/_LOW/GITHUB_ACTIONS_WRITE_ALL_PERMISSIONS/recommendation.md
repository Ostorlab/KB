Allow only the reading of the code for the whole workflow, and add a permission to the job that needs it:

```yaml
name: Release
on: push
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npm test
  release:
    needs: test
    permissions:
      contents: write
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: ./release.sh
```

- When `permissions` is written, every permission that is not in the list is refused. A step without the right permission fails with `Resource not accessible by integration`. This error does not name the permission: look for it in the GitHub documentation of the API call or of the action that failed.
- In the settings of the organization or of the repository, set the default permissions of the token to read only. This protects the workflows that do not write `permissions`.
