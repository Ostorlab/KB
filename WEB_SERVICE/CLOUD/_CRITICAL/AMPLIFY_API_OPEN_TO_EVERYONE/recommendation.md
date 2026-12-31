**Remove the global rule, and give each type a rule that names the people who need its records.** What no rule allows is closed. In this example, everyone can read the products, only the group `Admins` can change them, and each user can read and change only their own orders:

=== "Amplify Gen 1"

	```graphql
	type Product
	  @model
	  @auth(
	    rules: [
	      { allow: public, operations: [read] }
	      { allow: groups, groups: ["Admins"] }
	    ]
	  ) {
	  id: ID!
	  name: String!
	  price: Float!
	}

	type Order @model @auth(rules: [{ allow: owner }]) {
	  id: ID!
	  address: String!
	  status: String!
	  owner: String @auth(rules: [{ allow: owner, operations: [read, delete] }])
	}
	```

=== "Amplify Gen 2"

	```typescript
	const schema = a.schema({
	  Product: a
	    .model({
	      name: a.string().required(),
	      price: a.float().required(),
	    })
	    .authorization((allow) => [
	      allow.publicApiKey().to(["read"]),
	      allow.group("Admins"),
	    ]),
	  Order: a
	    .model({
	      address: a.string().required(),
	      status: a.string().required(),
	      owner: a
	        .string()
	        .authorization((allow) => [allow.owner().to(["read", "delete"])]),
	    })
	    .authorization((allow) => [allow.owner()]),
	});
	```

- With `allow: owner`, Amplify writes the user who creates a record into the field `owner`. The rule on this field is needed too, because without it a user can give their record to somebody else.
- `allow: private`, or `allow.authenticated()` in Gen 2, accepts every user with a login. This is not enough when everyone can create an account, because each user can then change the records of all the others.
- When visitors without a login must send something, such as a message of a contact form, let them only create it with `{ allow: public, operations: [create] }`. Nobody without a login can read, change or delete the messages of others then. A program can still send many of them, so limit the number of requests with AWS WAF.
- Give a Lambda function access to the API with `amplify update function`, or with `allow.resource` in Gen 2, and not with the API key. The API then accepts the IAM role of the function, and the types need no rule for it.
- In a Gen 1 project with the AWS CDK, remove `sandboxModeEnabled: true` from the `translationBehavior` of the API.
- Changed rules only protect the records after they are deployed, for example with `amplify push`. Then send a mutation with only the API key, and check that the API refuses it.
- If the API was open, treat the records as published. Deploy the new rules first. Then replace the passwords and the keys that the records hold, and look for records that you do not recognize.
