**Remove the secret from the outputs, keep it in AWS Secrets Manager, and give only its ARN.** To read the value, a user then needs the permission `secretsmanager:GetSecretValue`, which the AWS managed policies `ViewOnlyAccess`, `SecurityAudit` and `ReadOnlyAccess` do not give. When the secret has a customer-managed KMS key, the user also needs `kms:Decrypt` for this key. The default key needs no other permission.

An access key is often not needed at all. **Use a role where you can, because a role has no key that can be stolen.** EC2 takes it from an instance profile, ECS from a task role and Lambda from an execution role. The pipelines of GitHub and GitLab can assume a role with OpenID Connect.

This template keeps the key of a user and the password of a database in AWS Secrets Manager:

```yaml
Resources:
  DeployUser:
    Type: AWS::IAM::User

  DeployKey:
    Type: AWS::IAM::AccessKey
    Properties:
      UserName: !Ref DeployUser
      Serial: 1

  DeployKeySecret:
    Type: AWS::SecretsManager::Secret
    Properties:
      SecretString: !Sub '{"id": "${DeployKey}", "secret": "${DeployKey.SecretAccessKey}"}'

  Database:
    Type: AWS::RDS::DBInstance
    Properties:
      Engine: postgres
      DBInstanceClass: db.t4g.micro
      AllocatedStorage: "20"
      StorageEncrypted: true
      PubliclyAccessible: false
      MasterUsername: shop
      ManageMasterUserPassword: true

Outputs:
  DeployKeySecretArn:
    Value: !Ref DeployKeySecret

  DatabaseSecretArn:
    Value: !GetAtt Database.MasterUserSecret.SecretArn
```

- **If a secret was in the outputs, remove the output and replace the secret**, because everyone who could describe the stack can have a copy. For an access key, increase its `Serial` by one in the same update that removes the output: CloudFormation then creates a new key and deletes the old one. For a password or a client secret, create a new one and remove the old one.
- Look for requests with the old access key that you do not recognize: `aws cloudtrail lookup-events --lookup-attributes AttributeKey=AccessKeyId,AttributeValue=<ID of the key>`. This history goes back 90 days, and each Region has its own.
- Look at the outputs of your other stacks too, in the console or with `aws cloudformation describe-stacks --stack-name <name of the stack>`.
- Another template can read the value from Secrets Manager in the properties of a resource, with `{{resolve:secretsmanager:<ARN of the secret>:SecretString:secret}}`. An application can read it with the API `GetSecretValue`.
- For an app client of Amazon Cognito, set `PublishSecretsInAWSSecretsManager: true`, and give the attribute `ClientSecretArn` in the outputs.
- Do not move the secret to the `Metadata` of a resource. Everyone with the permission `cloudformation:DescribeStackResource` can read it there as plain text, with the command `aws cloudformation describe-stack-resource`. `NoEcho` does not hide it there either.
