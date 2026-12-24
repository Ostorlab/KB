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

- When `permissions` is written, every permission that is not in the list is refused. To find the missing ones, run the workflow and read the errors.
- In the settings of the organization or of the repository, set the default permissions of the token to read only. This protects the workflows that do not write `permissions`.
