Remove the variable from the file:

```yaml
deploy:
  script:
    - ./deploy.sh
```

- To study a problem, start one pipeline by hand from the page **Build > Pipelines > New pipeline**, and give the variable to this pipeline only.
- **Delete the logs of the jobs that ran with this variable, and replace the secrets that they contain.** To remove the variable does not remove the old logs.
- Do not count on the masked variables. The mask does not cover every value and every form of a value, and a debug log shows more than a normal one.
- Never set this variable in the configuration of a runner. GitLab then does not know that the logs are debug logs, and shows them to everyone who can read the logs of the project.
