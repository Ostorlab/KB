Limit each device to its own topics. AWS IoT replaces the variable `iot:Connection.Thing.ThingName` with the name of the device that is connected, so one policy is enough for all of them:

=== "Terraform"

	```hcl
	locals {
	  iot = "arn:aws:iot:eu-west-1:${var.account_id}"
	}

	resource "aws_iot_policy" "thermostat" {
	  name = "thermostat"

	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [
	      {
	        Effect   = "Allow"
	        Action   = "iot:Connect"
	        Resource = "${local.iot}:client/$${iot:Connection.Thing.ThingName}"
	      },
	      {
	        Effect   = "Allow"
	        Action   = ["iot:Publish", "iot:Receive"]
	        Resource = "${local.iot}:topic/thermostats/$${iot:Connection.Thing.ThingName}/*"
	      },
	      {
	        Effect   = "Allow"
	        Action   = "iot:Subscribe"
	        Resource = "${local.iot}:topicfilter/thermostats/$${iot:Connection.Thing.ThingName}/*"
	      }
	    ]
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
	            Action: iot:Connect
	            Resource: !Sub arn:aws:iot:${AWS::Region}:${AWS::AccountId}:client/${!iot:Connection.Thing.ThingName}
	          - Effect: Allow
	            Action:
	              - iot:Publish
	              - iot:Receive
	            Resource: !Sub arn:aws:iot:${AWS::Region}:${AWS::AccountId}:topic/thermostats/${!iot:Connection.Thing.ThingName}/*
	          - Effect: Allow
	            Action: iot:Subscribe
	            Resource: !Sub arn:aws:iot:${AWS::Region}:${AWS::AccountId}:topicfilter/thermostats/${!iot:Connection.Thing.ThingName}/*
	```

- Use a different certificate for each device, attached to one thing. You can then revoke the certificate of a stolen device without stopping the others.
- Keep the topics that carry the commands separate from the ones that carry the measures, and let the devices only read the first ones.
- Turn on the audit of AWS IoT Device Defender. It reports the policies that are too wide and the certificates that several devices share.
