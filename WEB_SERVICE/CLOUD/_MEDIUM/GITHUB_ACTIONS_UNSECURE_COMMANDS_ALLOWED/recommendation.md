Remove the variable, and use the files that replace the old commands: `GITHUB_ENV` for the variables and `GITHUB_PATH` for the path.

```yaml
name: Build
on: push
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - run: echo "VERSION=1.4.2" >> "$GITHUB_ENV"
      - run: ./build.sh
```

- When an action needs the old commands, update it to a current version, or replace it if nobody maintains it.
- Do not write a text from a stranger in `GITHUB_ENV` either: a new line in the text defines another variable.
