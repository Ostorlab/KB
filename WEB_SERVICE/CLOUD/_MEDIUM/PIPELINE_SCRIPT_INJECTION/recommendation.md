Let the script read the text from **an environment variable**. The shell then uses it as data, and never as code:

=== "Azure Pipelines"

	```yaml
	trigger: [main]
	pool:
	  vmImage: ubuntu-latest
	steps:
	  - script: echo "Building $MESSAGE"
	    env:
	      MESSAGE: $(Build.SourceVersionMessage)
	```

=== "Jenkins"

	```groovy
	pipeline {
	    agent any
	    stages {
	        stage('Analyze') {
	            steps {
	                sh 'sonar-scanner -Dsonar.pullrequest.branch="$CHANGE_BRANCH"'
	            }
	        }
	    }
	}
	```

- In Azure Pipelines, do not use the macro `$(...)` in a script for a text that somebody else chooses. The `env` setting of the step gives it to the script. In PowerShell, read it with `$env:MESSAGE`.
- In Jenkins, put the script between single quotes. Groovy replaces `${...}` only between double quotes, and the shell finds the same variables in its environment.
- Keep the double quotes around the variable in the shell, as in `"$MESSAGE"`.
- A variable that gets the text and is then written in a script has the same problem.
- Give the job only the secrets that it needs, and build the pull requests of other people on machines that are deleted after the job.
