**Name the action by the full hash of a commit** that you have reviewed. It has 40 characters, and nobody can change the content of a commit:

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
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      - uses: example/publish-action@<HASH_OF_THE_REVIEWED_COMMIT> # v2.4.1
        with:
          token: ${{ secrets.NPM_TOKEN }}
```

- Keep the version in a comment on the same line. When Dependabot is turned on for `github-actions` in `.github/dependabot.yml`, it updates the hash and the comment together.
- Take the hash from a release or from a branch of the repository of the action. A link to a commit does not prove where it comes from, because GitHub also shows the commits of the forks at the address of the original repository.
- **As an alternative, use a lockfile.** The command `gh actions-lock`, an extension of the GitHub command line, writes the commit of each action in `.github/workflows/actions.lock`, and also the ones of the actions that these actions use. GitHub then runs only these commits, and the workflows can keep the tags. A lockfile does not cover the reusable workflows of other repositories: name them by the hash of a commit.
- The actions of GitHub itself, such as `actions/checkout`, are not part of this finding: GitHub also runs your workflows, so it is not one more author to trust. The example names it by a hash too, because the setting of the last point asks for it.
- Give each job only the secrets and the permissions that it needs. When an action needs none, run it in its own job, without secrets and with `permissions: {}`.
- To apply this everywhere, turn on **Require actions to be pinned to a full-length commit SHA** in the settings of the organization. A workflow that uses a tag without a lockfile then fails.
