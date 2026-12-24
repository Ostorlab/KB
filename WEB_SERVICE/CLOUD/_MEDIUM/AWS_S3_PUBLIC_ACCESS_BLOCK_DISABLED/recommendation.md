Turn on the four settings, and write all of them explicitly:

=== "Terraform"

	```hcl
	resource "aws_s3_bucket_public_access_block" "assets" {
	  bucket                  = aws_s3_bucket.assets.id
	  block_public_acls       = true
	  ignore_public_acls      = true
	  block_public_policy     = true
	  restrict_public_buckets = true
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Assets:
	    Type: AWS::S3::Bucket
	    Properties:
	      PublicAccessBlockConfiguration:
	        BlockPublicAcls: true
	        IgnorePublicAcls: true
	        BlockPublicPolicy: true
	        RestrictPublicBuckets: true
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.s3_bucket:
	        name: example-assets
	        public_access:
	          block_public_acls: true
	          ignore_public_acls: true
	          block_public_policy: true
	          restrict_public_buckets: true
	```

- Before the change, check if someone uses the public access of the bucket. The access stops as soon as the settings are on.
- To publish files, keep the bucket private and serve them with CloudFront and an origin access control.
- When no bucket of the account needs to be public, turn on the same four settings for the whole account. In Terraform, use the `aws_s3_account_public_access_block` resource. The account settings then protect every bucket, whatever its own configuration.
