Remove the option or the variable. When a certificate of your company is the reason for it, **trust this certificate** instead of accepting all of them:

=== "Dockerfile"

	```dockerfile
	FROM debian:13-slim
	RUN apt-get update && apt-get install -y ca-certificates curl
	COPY company-ca.crt /usr/local/share/ca-certificates/company-ca.crt
	RUN update-ca-certificates
	RUN curl -fsSLo /usr/local/bin/tool https://downloads.example.com/tool
	ENV NODE_EXTRA_CA_CERTS=/usr/local/share/ca-certificates/company-ca.crt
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
	        - name: NODE_EXTRA_CA_CERTS
	          value: /etc/company/ca.crt
	      volumeMounts:
	        - name: company-ca
	          mountPath: /etc/company
	  volumes:
	    - name: company-ca
	      configMap:
	        name: company-ca
	```

=== "Docker Compose"

	```yaml
	services:
	  web:
	    image: registry.example.com/web:1.8.0
	    environment:
	      SSL_CERT_FILE: /etc/company/ca.crt
	    volumes:
	      - ./company-ca.crt:/etc/company/ca.crt:ro
	```

=== "GitHub Actions"

	```yaml
	name: Build
	on: push
	jobs:
	  build:
	    runs-on: ubuntu-latest
	    steps:
	      - uses: actions/checkout@v7
	      - run: git -c http.sslCAInfo="$PWD/company-ca.crt" clone https://git.example.com/shop/lib.git
	```

=== "GitLab CI"

	```yaml
	build:
	  before_script:
	    - cp company-ca.crt /usr/local/share/ca-certificates/ && update-ca-certificates
	```

=== "Azure Pipelines"

	```yaml
	pool:
	  vmImage: ubuntu-latest
	steps:
	  - script: git -c http.sslCAInfo="$PWD/company-ca.crt" clone https://git.example.com/shop/lib.git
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
	      - run: git -c http.sslCAInfo="$PWD/company-ca.crt" clone https://git.example.com/shop/lib.git
	```

=== "Jenkins"

	```groovy
	pipeline {
	    agent any
	    stages {
	        stage('Build') {
	            steps {
	                sh 'git -c http.sslCAInfo="$PWD/company-ca.crt" clone https://git.example.com/shop/lib.git'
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
	          - git -c http.sslCAInfo="$PWD/company-ca.crt" clone https://git.example.com/shop/lib.git
	```

=== "Ansible"

	```yaml
	- hosts: workers
	  tasks:
	    - ansible.builtin.get_url:
	        url: https://downloads.example.com/tool
	        dest: /usr/local/bin/tool
	        ca_path: /etc/pki/ca-trust/source/anchors/company-ca.crt
	    - ansible.builtin.rpm_key:
	        key: https://packages.example.com/signing-key.asc
	        fingerprint: <FINGERPRINT_OF_THE_KEY>
	    - ansible.builtin.dnf:
	        name: internal-package
	```

=== "Terraform"

	```hcl
	resource "aws_instance" "worker" {
	  ami           = "ami-0123456789abcdef0"
	  instance_type = "t3.micro"
	  user_data     = <<-EOF
	    #!/bin/bash
	    rpm --import https://packages.example.com/signing-key.asc
	    yum install -y internal-package
	  EOF
	}
	```

- For an internal package repository, sign the packages and install the public key of the repository, then remove the option that skips the signature.
- When a certificate has expired or has the wrong name, fix the certificate of the server. The option hides the problem and removes the protection for every client.
- If a token or a password was sent through such a connection on a network that you do not control, replace it.
