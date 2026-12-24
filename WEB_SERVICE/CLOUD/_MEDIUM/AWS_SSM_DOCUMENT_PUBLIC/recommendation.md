Share the document only with the accounts that run it, or remove the `permissions` setting to keep it private:

=== "Terraform"

	```hcl
	resource "aws_ssm_document" "install" {
	  name            = "install-agent"
	  document_type   = "Command"
	  document_format = "YAML"
	  content         = file("install-agent.yaml")

	  permissions = {
	    type        = "Share"
	    account_ids = "111122223333"
	  }
	}
	```

- Turn on the setting that blocks the public sharing of documents, in each region that you use. It does not stop the documents that are already public, so review these first.
- Do not write secrets in a document. Read them from Parameter Store or Secrets Manager when the command runs.
- If the document contained a password or a token, replace it. Removing the sharing does not remove the copies that others already made.
