Remove the variable, and use the files that replace the old commands: `GITHUB_ENV` for `::set-env` and `GITHUB_PATH` for `::add-path`. If the workflow also has `::set-output` or `::save-state`, which are old too, use `GITHUB_OUTPUT` and `GITHUB_STATE`.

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
- Do not write a text that an attacker can choose in `GITHUB_ENV` either: a new line in the text defines another variable.
