In the past, a step could change the environment of the next steps by printing a command such as `::set-env name=NAME::value`. GitHub turned these commands off, because the runner accepts them **from everything that a step prints**, and not only from the workflow itself.

This workflow turns them on again with `ACTIONS_ALLOW_UNSECURE_COMMANDS`.

If an attacker can make a step print a text, they can use these commands. This text can be the title of an issue, the message of a commit, the name of a file or the answer of a server. The attacker can then:

- Set a variable such as `LD_PRELOAD` or `NODE_OPTIONS`, and run code in the next steps.
- Add a directory to `PATH`, so that the next steps start a program of the attacker.

This code runs with the secrets and the token of the job.

The following workflow allows the old commands:

```yaml
name: Build
on: push
env:
  ACTIONS_ALLOW_UNSECURE_COMMANDS: true
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - run: echo "::set-env name=VERSION::1.4.2"
      - run: ./build.sh
```
