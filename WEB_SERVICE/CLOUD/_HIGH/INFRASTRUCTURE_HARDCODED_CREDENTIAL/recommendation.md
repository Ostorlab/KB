**Replace the credential first.** Create a new one, deploy it, and disable the old one. To remove the value from the file is not enough, because the history of the repository and the copies still contain it.

Then keep the new value in a secret store, and give only its name to the code:

=== "Terraform"

	```hcl
	resource "aws_db_instance" "shop" {
	  identifier                  = "shop"
	  engine                      = "postgres"
	  instance_class              = "db.t4g.micro"
	  allocated_storage           = 20
	  username                    = "shop"
	  manage_master_user_password = true
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  ShopDatabase:
	    Type: AWS::RDS::DBInstance
	    Properties:
	      Engine: postgres
	      DBInstanceClass: db.t4g.micro
	      AllocatedStorage: "20"
	      MasterUsername: shop
	      ManageMasterUserPassword: true
	```

=== "Bicep"

	```bicep
	resource vault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
	  name: 'example-vault'
	}

	// database.bicep declares the parameter with @secure() and without a default value.
	module database 'database.bicep' = {
	  name: 'database'
	  params: {
	    administratorPassword: vault.getSecret('database-password')
	  }
	}
	```

=== "Kubernetes"

	```yaml
	apiVersion: external-secrets.io/v1
	kind: ExternalSecret
	metadata:
	  name: shop-database
	spec:
	  secretStoreRef:
	    kind: ClusterSecretStore
	    name: company-vault
	  data:
	    - secretKey: password
	      remoteRef:
	        key: shop/database
	        property: password
	```

=== "Docker Compose"

	```yaml
	services:
	  database:
	    image: postgres:17
	    environment:
	      POSTGRES_PASSWORD_FILE: /run/secrets/database_password
	    secrets:
	      - database_password

	secrets:
	  database_password:
	    environment: DATABASE_PASSWORD
	```

=== "Dockerfile"

	```dockerfile
	# syntax=docker/dockerfile:1
	FROM node:24-slim
	RUN --mount=type=secret,id=npm_token,env=NPM_TOKEN npm ci
	```

=== "GitHub Actions"

	```yaml
	name: Deploy
	on: push
	env:
	  DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}
	```

=== "GitLab CI"

	```yaml
	# DEPLOY_TOKEN is a masked and protected variable of the project.
	deploy:
	  script:
	    - ./deploy.sh --token "$DEPLOY_TOKEN"
	```

=== "Azure Pipelines"

	```yaml
	# DEPLOY_TOKEN is a secret variable of the pipeline. A script gets it only through `env`.
	steps:
	  - script: ./deploy.sh
	    env:
	      DEPLOY_TOKEN: $(DEPLOY_TOKEN)
	```

=== "CircleCI"

	```yaml
	# DEPLOY_TOKEN is a variable of the context `production`.
	version: 2.1
	jobs:
	  deploy:
	    docker:
	      - image: cimg/base:2026.10
	    steps:
	      - checkout
	      - run: ./deploy.sh
	workflows:
	  release:
	    jobs:
	      - deploy:
	          context: production
	```

=== "Jenkins"

	```groovy
	pipeline {
	    agent any
	    environment {
	        DEPLOY_TOKEN = credentials('deploy-token')
	    }
	    stages {
	        stage('Deploy') {
	            steps {
	                sh './deploy.sh'
	            }
	        }
	    }
	}
	```

=== "Bitbucket Pipelines"

	```yaml
	# FTP_PASSWORD is a secured variable of the repository.
	pipelines:
	  default:
	    - step:
	        script:
	          - pipe: atlassian/ftp-deploy:0.7.1
	            variables:
	              USER: shop
	              PASSWORD: $FTP_PASSWORD
	              SERVER: ftp.example.com
	              REMOTE_PATH: /var/www/shop
	```

=== "Ansible"

	```yaml
	- hosts: databases
	  vars:
	    database_password: "{{ lookup('community.hashi_vault.vault_kv2_get', 'shop/database').secret.password }}"
	```

- Prefer a method without a long-lived secret when the service offers one, such as a workload identity, an IAM role or an OpenID Connect token for a pipeline.
- In Terraform, a variable marked `sensitive` hides the value in the output, but not in the state. Protect the state like a secret, or use a write-only argument when the resource has one.
- Look at the access logs of the service for a use of the old credential that you do not recognize.
- Add a secret scanner to the pipeline, so that the next credential is found before it is merged.
