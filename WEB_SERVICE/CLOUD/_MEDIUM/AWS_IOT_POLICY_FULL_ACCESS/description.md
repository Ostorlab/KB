The devices of an IoT system exchange messages through **topics**. A policy says which topics a device can read and which ones it can write. This policy allows all of them.

The certificate that identifies a device is stored in the device itself. It is in the hands of a customer, a thief, or an attacker who bought one to study it. Someone who takes the certificate out of one device receives everything that the policy allows:

- they read the messages of all the other devices, with the data of the other customers;
- they send commands to these devices, or false measures to the application, in the name of any device;
- they change the state that the application stores for a device, called its shadow.

The following configurations give every topic to each device:

=== "Terraform"

	```hcl
	resource "aws_iot_policy" "thermostat" {
	  name = "thermostat"

	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect   = "Allow"
	      Action   = "iot:*"
	      Resource = "*"
	    }]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  ThermostatPolicy:
	    Type: AWS::IoT::Policy
	    Properties:
	      PolicyName: thermostat
	      PolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Action: iot:*
	            Resource: "*"
	```
