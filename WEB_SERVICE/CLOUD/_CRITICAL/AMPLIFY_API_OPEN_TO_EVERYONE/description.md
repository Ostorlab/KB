The web and mobile applications of an AWS Amplify project send their requests directly to a GraphQL API of AWS AppSync, without a server of your own in between. Amplify makes this API from a schema, which is a GraphQL file in Amplify Gen 1 and TypeScript in Gen 2. Each type with `@model`, or each `a.model` in Gen 2, gets a table in Amazon DynamoDB, with queries to read its records and mutations to change them. **Only the authorization rules of the schema decide who can use these queries and mutations.**

A rule with `allow: public`, or `allow.publicApiKey()` in Gen 2, accepts the requests of everyone who has the API key. This key is not secret: Amplify writes it into the configuration of the application, so it is in every copy of the application, and everyone on the internet can send requests with it. A new key does not help, because the next version of the application has it too.

These settings let everyone change and delete the records of others:

- `@auth(rules: [{ allow: public }])` on a type. Without `operations`, a rule allows all of them: `create`, `read`, `update` and `delete`.
- `allow: public` with `update` or `delete` in its `operations`.
- The global rule `input AMPLIFY { globalAuthRule: AuthRule = { allow: public } }`. The Amplify CLI writes it into each new schema, for the first tests. It opens every type that has no `@auth` rule. In a Gen 1 project with the AWS CDK, `sandboxModeEnabled: true` does the same.
- `allow.publicApiKey()` on a model or on the whole schema in Gen 2, without `.to([...])`, or with `update` or `delete` in it.

`allow: public` with `provider: iam`, or `allow.guest()` in Gen 2, accepts the guests of an Amazon Cognito identity pool instead of the API key. The application contains the ID of this pool too, so when the pool allows guests, everyone can use the API without a login.

The rules of a type add up. A `public` rule stays open when another rule of the same type names the owner of the record or a group.

`allow: public` is only fine with `operations: [read]`, for data that is public on purpose, such as the products of a shop, and with `operations: [create]`, for what visitors send, such as the messages of a contact form.

An attacker opens the application, and reads the address and the key of the API in its files or in its requests. Then the attacker can:

- Copy the open records, for example the names, the addresses and the messages of all the users.
- Change them, for example the price of a product, the role of an account, or a link that the application shows to its users.
- Delete them, or create so many that the tables grow without a limit. The owner of the project pays for these requests and for the storage.

The following schemas give all the records to everyone:

=== "Rule of a type"

	```graphql
	type Order @model @auth(rules: [{ allow: public }]) {
	  id: ID!
	  customer: String!
	  address: String!
	  status: String!
	}
	```

=== "Global rule"

	```graphql
	input AMPLIFY {
	  globalAuthRule: AuthRule = { allow: public }
	}

	type Order @model {
	  id: ID!
	  customer: String!
	  address: String!
	  status: String!
	}
	```

=== "Amplify Gen 2"

	```typescript
	const schema = a.schema({
	  Order: a
	    .model({
	      customer: a.string().required(),
	      address: a.string().required(),
	      status: a.string().required(),
	    })
	    .authorization((allow) => [allow.publicApiKey()]),
	});
	```
