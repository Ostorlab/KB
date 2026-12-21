A script is downloaded from the network and **executed immediately**, usually by sending the output of `curl` or `wget` to a shell. Nothing verifies that the script is the expected one.

Each execution runs whatever the remote server returns at that moment. If the server, the domain or the account that hosts the script is compromised, an attacker can change it and run their own commands. What they obtain depends on the place:

- In the build of an image, they can add a backdoor to the image, which is deployed with the application.
- In a pipeline, they can steal the secrets of the pipeline, such as registry tokens or cloud credentials, and change what is released.
- In a container or on a server that starts, they control this workload and its permissions.

The attack is hard to notice, because the code of the repository does not change. When the script is downloaded over plain HTTP, an attacker on the network can replace it without compromising the server.

The same problem exists when a pipeline includes a configuration file from another server.

The following examples run a remote script without checking it:

=== "Dockerfile"

	```dockerfile
	FROM debian:13-slim
	RUN apt-get update && apt-get install -y curl
	RUN curl -sSL https://get.example.com/install.sh | sh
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
	      image: debian:13-slim
	      command: ["sh", "-c", "curl -sSL https://get.example.com/install.sh | sh"]
	```

=== "GitHub Actions"

	```yaml
	name: Build
	on: push
	jobs:
	  build:
	    runs-on: ubuntu-latest
	    steps:
	      - run: curl -sSL https://get.example.com/install.sh | bash
	```

=== "GitLab CI"

	```yaml
	include:
	  - remote: https://ci.example.com/pipeline.yml

	build:
	  script:
	    - curl -sSL https://get.example.com/install.sh | bash
	```

=== "Ansible"

	```yaml
	- hosts: workers
	  tasks:
	    - name: Install the tool
	      ansible.builtin.shell: curl -sSL https://get.example.com/install.sh | bash
	```

=== "Terraform"

	```hcl
	resource "aws_instance" "worker" {
	  ami           = "ami-0123456789abcdef0"
	  instance_type = "t3.micro"
	  user_data     = <<-EOF
	    #!/bin/bash
	    curl -sSL https://get.example.com/install.sh | bash
	  EOF
	}
	```
