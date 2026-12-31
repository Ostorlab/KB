CloudFormation keeps the outputs of a stack as plain text, and no setting of the template can hide them. **Everyone with the permission `cloudformation:DescribeStacks` can read them**, in the console or with the command `aws cloudformation describe-stacks`. The AWS managed policies `ViewOnlyAccess`, `SecurityAudit` and `ReadOnlyAccess` all give this permission, so people and tools that should only look at the configuration get the secret too. When an output has an `Export`, the command `aws cloudformation list-exports` shows it as well.

These values are secrets:

- `SecretAccessKey` of an `AWS::IAM::AccessKey`. AWS shows this key only once, when it is created, but the output shows it as long as the stack exists.
- `ClientSecret` of an `AWS::Cognito::UserPoolClient`.
- A parameter with a password, also as a part of a longer text such as the address of a database. `NoEcho` hides the value of the parameter itself, but **not the outputs that use it**.
- The stream keys of Amazon IVS: `Value` of an `AWS::IVS::StreamKey` and `StreamKey` of an `AWS::IVS::IngestConfiguration`. Everyone who has such a key can send a video to the channel.
- `Value` of an `AWS::Route53GlobalResolver::AccessToken`, `BillingToken` of an `AWS::ManagedBlockchain::Accessor` and `Details.WebhookDetails.WebhookUrl` of an `AWS::EventsV2::EventSource`.
- Any other attribute that is a secret key, a token or a password. The page of each resource type in the template reference says under `Return values` what its attributes are.

An attacker who steals an account or a token with read-only access, for example the one of a monitoring tool, can then:

- Use the access key with all the rights of its user, from any IP address. The key works until somebody deactivates or deletes it. Removing the read-only account or token that gave it away changes nothing.
- Log in to the database, or act as the application, with the password or the client secret.

In the following template, the output `DeploySecretKey` shows the secret key of a user. The output `DatabaseAddress` shows the password of a database, although its parameter has `NoEcho`:

```yaml
Parameters:
  DatabasePassword:
    Type: String
    NoEcho: true

Resources:
  DeployUser:
    Type: AWS::IAM::User

  DeployKey:
    Type: AWS::IAM::AccessKey
    Properties:
      UserName: !Ref DeployUser

  Database:
    Type: AWS::RDS::DBInstance
    Properties:
      Engine: postgres
      DBInstanceClass: db.t4g.micro
      AllocatedStorage: "20"
      StorageEncrypted: true
      PubliclyAccessible: false
      MasterUsername: shop
      MasterUserPassword: !Ref DatabasePassword

Outputs:
  DeploySecretKey:
    Value: !GetAtt DeployKey.SecretAccessKey

  DatabaseAddress:
    Value: !Sub postgres://shop:${DatabasePassword}@${Database.Endpoint.Address}/shop
```
