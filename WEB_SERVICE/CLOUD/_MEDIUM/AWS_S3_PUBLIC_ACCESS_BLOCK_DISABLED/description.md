S3 **Block Public Access** is a safety net with four settings. It keeps a bucket private even when someone adds a public policy or a public access control list (ACL) by mistake:

- `block_public_acls` refuses new public ACLs, and `ignore_public_acls` cancels the effect of the existing ones.
- `block_public_policy` refuses new public policies, and `restrict_public_buckets` limits the access to a bucket that already has one.

Since April 2023, AWS turns on these four settings for every new bucket. An access point of a bucket has the same four settings. The configuration of this bucket or of this access point turns off at least one of them.

The bucket is not public only because of this. But the next mistake in a policy or an ACL will take effect immediately, and can expose the files to everyone.

In Terraform, a setting that is missing from the `aws_s3_bucket_public_access_block` resource has the value `false`. Declaring this resource with only some of the settings therefore turns off the others.

The following configurations turn off the protections against public policies:

=== "Terraform"

	```hcl
	resource "aws_s3_bucket_public_access_block" "assets" {
	  bucket                  = aws_s3_bucket.assets.id
	  block_public_acls       = true
	  ignore_public_acls      = true
	  block_public_policy     = false
	  restrict_public_buckets = false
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
	        BlockPublicPolicy: false
	        RestrictPublicBuckets: false
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.s3_bucket:
	        name: shop-backups
	        public_access:
	          block_public_acls: false
	          block_public_policy: false
	          ignore_public_acls: false
	          restrict_public_buckets: false
	```
