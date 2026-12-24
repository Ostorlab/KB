A **Systems Manager document** contains the commands that AWS runs on your servers, for example to install an application or to change its configuration. This document is shared with the account `All`, which means every AWS account.

Anyone can then read the document. Its commands describe how your servers are built: addresses, names of buckets and packages, versions of software, and sometimes passwords or tokens written in the commands. An attacker uses these details to prepare the next steps, or uses the credentials directly.

The following configuration shares a document with everyone:

=== "Terraform"

	```hcl
	resource "aws_ssm_document" "install" {
	  name            = "install-agent"
	  document_type   = "Command"
	  document_format = "YAML"
	  content         = file("install-agent.yaml")

	  permissions = {
	    type        = "Share"
	    account_ids = "All"
	  }
	}
	```
