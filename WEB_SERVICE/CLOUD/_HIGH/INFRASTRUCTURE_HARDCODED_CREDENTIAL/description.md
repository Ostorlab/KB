A setting that expects a password, a token or a private key contains **its real value in the code**.

Everyone who can read the repository can use the credential: the developers, the tools connected to the repository, and an attacker who obtains one copy of the code. The value is also copied to other places, which are often easier to reach:

- The history of the repository keeps it after it is removed from the file.
- Terraform writes it in its state file.
- A variable of a Dockerfile stays in the image, for everyone who can pull this image.
- The variables of a container are visible to everyone who can read its definition in the cluster or in the cloud console.

The `data` of a Kubernetes `Secret` is encoded in base64. This is not encryption: anyone can decode the value.

The default value of a Terraform variable, of a CloudFormation parameter or of a Bicep parameter is also in the code, so it has the same problem.

The value is not shown in this report. The following examples have the same problem:

=== "Terraform"

	```hcl
	resource "aws_db_instance" "shop" {
	  identifier        = "shop"
	  engine            = "postgres"
	  instance_class    = "db.t4g.micro"
	  allocated_storage = 20
	  username          = "shop"
	  password          = "<THE_REAL_PASSWORD>"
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
	      MasterUserPassword: <THE_REAL_PASSWORD>
	```

=== "Bicep"

	```bicep
	resource server 'Microsoft.Sql/servers@2023-08-01' = {
	  name: 'example-shop'
	  location: resourceGroup().location
	  properties: {
	    administratorLogin: 'shop'
	    administratorLoginPassword: '<THE_REAL_PASSWORD>'
	  }
	}
	```

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Secret
	metadata:
	  name: shop-database
	data:
	  password: <THE_REAL_PASSWORD_IN_BASE64>
	```

=== "Docker Compose"

	```yaml
	services:
	  database:
	    image: postgres:17
	    environment:
	      POSTGRES_PASSWORD: <THE_REAL_PASSWORD>
	```

=== "Dockerfile"

	```dockerfile
	FROM node:24-slim
	ENV NPM_TOKEN=<THE_REAL_TOKEN>
	RUN npm ci
	```

=== "GitHub Actions"

	```yaml
	name: Deploy
	on: push
	env:
	  DEPLOY_TOKEN: <THE_REAL_TOKEN>
	```

=== "GitLab CI"

	```yaml
	variables:
	  DEPLOY_TOKEN: <THE_REAL_TOKEN>
	```

=== "Azure Pipelines"

	```yaml
	variables:
	  deployToken: <THE_REAL_TOKEN>
	steps:
	  - script: ./deploy.sh
	```

=== "CircleCI"

	```yaml
	version: 2.1
	jobs:
	  build:
	    docker:
	      - image: cimg/base:2026.10
	    environment:
	      DEPLOY_TOKEN: <THE_REAL_TOKEN>
	    steps:
	      - checkout
	      - run: ./deploy.sh
	```

=== "Jenkins"

	```groovy
	pipeline {
	    agent any
	    environment {
	        DEPLOY_TOKEN = '<THE_REAL_TOKEN>'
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
	pipelines:
	  default:
	    - step:
	        script:
	          - pipe: atlassian/ftp-deploy:0.7.1
	            variables:
	              USER: shop
	              PASSWORD: <THE_REAL_PASSWORD>
	              SERVER: ftp.example.com
	              REMOTE_PATH: /var/www/shop
	```

=== "Ansible"

	```yaml
	- hosts: databases
	  vars:
	    database_password: <THE_REAL_PASSWORD>
	```
