Install the software from a source that verifies what it downloads. From the best option to the last resort:

- **Use a package manager** with signed packages, and ask for a precise version.
- **Use an image that already contains the tool**, identified by its digest.
- **Download a fixed version and verify its checksum** before running it. When the content changes, the execution fails.

Each example uses the best option that its platform has. The Kubernetes one uses an image, identified by its digest, that already contains the tool. The GitLab one also verifies the included file with `integrity`. The others download a fixed version of the installer and verify its checksum. Replace each value between `<` and `>` with the one of the version you reviewed:

=== "Dockerfile"

	```dockerfile
	# syntax=docker/dockerfile:1
	FROM debian:13-slim
	ADD --checksum=sha256:<SHA256_OF_THE_REVIEWED_FILE> https://downloads.example.com/tool/1.4.2/install.sh /tmp/install.sh
	RUN sh /tmp/install.sh && rm /tmp/install.sh
	```

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: worker
	spec:
	  containers:
	    - name: worker
	      image: registry.example.com/worker@sha256:<DIGEST_OF_THE_IMAGE>
	```

=== "GitHub Actions"

	```yaml
	name: Build
	on: push
	jobs:
	  build:
	    runs-on: ubuntu-latest
	    steps:
	      - run: |
	          curl -fsSLo install.sh https://downloads.example.com/tool/1.4.2/install.sh
	          echo "<SHA256_OF_THE_REVIEWED_FILE>  install.sh" | sha256sum -c -
	          bash install.sh
	```

=== "GitLab CI"

	```yaml
	include:
	  - remote: https://ci.example.com/pipeline.yml
	    integrity: sha256-<BASE64_SHA256_OF_THE_REVIEWED_FILE>

	build:
	  script:
	    - curl -fsSLo install.sh https://downloads.example.com/tool/1.4.2/install.sh
	    - echo "<SHA256_OF_THE_REVIEWED_FILE>  install.sh" | sha256sum -c -
	    - bash install.sh
	```

=== "Azure Pipelines"

	```yaml
	pool:
	  vmImage: ubuntu-latest
	steps:
	  - bash: |
	      set -e
	      curl -fsSLo install.sh https://downloads.example.com/tool/1.4.2/install.sh
	      echo "<SHA256_OF_THE_REVIEWED_FILE>  install.sh" | sha256sum -c -
	      bash install.sh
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
	      - run: |
	          curl -fsSLo install.sh https://downloads.example.com/tool/1.4.2/install.sh
	          echo "<SHA256_OF_THE_REVIEWED_FILE>  install.sh" | sha256sum -c -
	          bash install.sh
	```

=== "Jenkins"

	```groovy
	pipeline {
	    agent any
	    stages {
	        stage('Build') {
	            steps {
	                sh '''
	                    curl -fsSLo install.sh https://downloads.example.com/tool/1.4.2/install.sh
	                    echo "<SHA256_OF_THE_REVIEWED_FILE>  install.sh" | sha256sum -c -
	                    bash install.sh
	                '''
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
	          - curl -fsSLo install.sh https://downloads.example.com/tool/1.4.2/install.sh
	          - echo "<SHA256_OF_THE_REVIEWED_FILE>  install.sh" | sha256sum -c -
	          - bash install.sh
	```

=== "Ansible"

	```yaml
	- hosts: workers
	  tasks:
	    - name: Download the reviewed version of the installer
	      ansible.builtin.get_url:
	        url: https://downloads.example.com/tool/1.4.2/install.sh
	        dest: /tmp/install.sh
	        checksum: sha256:<SHA256_OF_THE_REVIEWED_FILE>
	    - name: Install the tool
	      ansible.builtin.command: bash /tmp/install.sh
	```

=== "Terraform"

	```hcl
	resource "aws_instance" "worker" {
	  ami           = "ami-0123456789abcdef0"
	  instance_type = "t3.micro"
	  user_data     = <<-EOF
	    #!/bin/bash
	    set -e
	    curl -fsSLo /tmp/install.sh https://downloads.example.com/tool/1.4.2/install.sh
	    echo "<SHA256_OF_THE_REVIEWED_FILE>  /tmp/install.sh" | sha256sum -c -
	    bash /tmp/install.sh
	  EOF
	}
	```

- Take the checksum from a file that you have reviewed. A checksum downloaded from the same server at the same time gives no protection, because an attacker can change both.
- Read the script as well: many installers download other files, and these also need to be verified.
- Always use HTTPS, and never disable the certificate check with options such as `curl -k` or `wget --no-check-certificate`.
