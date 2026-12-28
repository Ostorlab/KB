A client that connects to a server checks the certificate of this server, and a package manager checks the signature of the packages. These checks prove that the content comes from the expected place. Here, an option or a variable **turns one of them off**.

Without the check, an attacker on the path between the machine and the server can answer in the place of the server. This can happen on a shared network, through a compromised DNS server or on a proxy. The attacker can then:

- Replace the file or the package that is downloaded, and run code in the build, the pipeline or the container.
- Read the credentials that are sent, such as a token given to `curl` or to `git`.
- Change the answers that the application receives, when the check is off while it runs.

Some variables, such as `NODE_TLS_REJECT_UNAUTHORIZED=0`, turn the check off for every connection of the program, and not only for the one that caused a problem.

The following examples accept any certificate or any package:

=== "Dockerfile"

	```dockerfile
	FROM debian:13-slim
	RUN curl -k -o /usr/local/bin/tool https://downloads.example.com/tool
	RUN apt-get install -y --allow-unauthenticated internal-package
	ENV NODE_TLS_REJECT_UNAUTHORIZED=0
	```

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: web
	spec:
	  containers:
	    - name: web
	      image: registry.example.com/web:1.8.0
	      env:
	        - name: NODE_TLS_REJECT_UNAUTHORIZED
	          value: "0"
	```

=== "Docker Compose"

	```yaml
	services:
	  web:
	    image: registry.example.com/web:1.8.0
	    environment:
	      PYTHONHTTPSVERIFY: 0
	```

=== "GitHub Actions"

	```yaml
	name: Build
	on: push
	jobs:
	  build:
	    runs-on: ubuntu-latest
	    steps:
	      - run: git -c http.sslVerify=false clone https://git.example.com/shop/lib.git
	```

=== "GitLab CI"

	```yaml
	variables:
	  GIT_SSL_NO_VERIFY: "1"
	```

=== "Azure Pipelines"

	```yaml
	pool:
	  vmImage: ubuntu-latest
	steps:
	  - script: git -c http.sslVerify=false clone https://git.example.com/shop/lib.git
	```

=== "CircleCI"

	```yaml
	version: 2.1
	jobs:
	  build:
	    docker:
	      - image: cimg/base:2026.10
	    steps:
	      - checkout
	      - run: git -c http.sslVerify=false clone https://git.example.com/shop/lib.git
	```

=== "Jenkins"

	```groovy
	pipeline {
	    agent any
	    stages {
	        stage('Build') {
	            steps {
	                sh 'git -c http.sslVerify=false clone https://git.example.com/shop/lib.git'
	            }
	        }
	    }
	}
	```

=== "Bitbucket Pipelines"

	```yaml
	image: node:24
	pipelines:
	  default:
	    - step:
	        script:
	          - git -c http.sslVerify=false clone https://git.example.com/shop/lib.git
	```

=== "Ansible"

	```yaml
	- hosts: workers
	  tasks:
	    - ansible.builtin.get_url:
	        url: https://downloads.example.com/tool
	        dest: /usr/local/bin/tool
	        validate_certs: false
	    - ansible.builtin.dnf:
	        name: internal-package
	        disable_gpg_check: true
	```

=== "Terraform"

	```hcl
	resource "aws_instance" "worker" {
	  ami           = "ami-0123456789abcdef0"
	  instance_type = "t3.micro"
	  user_data     = <<-EOF
	    #!/bin/bash
	    yum install -y --nogpgcheck internal-package
	  EOF
	}
	```
