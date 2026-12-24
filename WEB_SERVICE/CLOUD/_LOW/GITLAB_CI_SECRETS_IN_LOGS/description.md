The variable `CI_DEBUG_TRACE` makes the runner write each command that it runs, and **the value of all the variables of the job**. The variables of the project, the ones of the group and the credentials that GitLab creates for the job, such as `CI_JOB_TOKEN`, `CI_REGISTRY_PASSWORD` and `CI_DEPLOY_PASSWORD`, are all in the log. `CI_DEBUG_SERVICES` does the same for the services that run next to the job.

GitLab shows these logs only to the members who have at least the Developer role. But a developer can normally not read the protected variables, such as the ones that deploy to production: only the maintainers can. With the debug logs, every developer gets them, and also an attacker who controls the account of one developer. The logs also stay in GitLab after the job.

With these secrets, an attacker can use the registries, the servers and the cloud accounts that the pipeline deploys to.

The following pipeline writes the variables of all its jobs in the logs:

```yaml
variables:
  CI_DEBUG_TRACE: "true"

deploy:
  script:
    - ./deploy.sh
```
