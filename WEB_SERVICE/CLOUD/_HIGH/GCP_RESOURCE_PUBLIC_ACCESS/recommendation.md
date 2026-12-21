Give the role to the identity that uses the resource, such as the service account of an application or a group of people:

=== "Terraform"

	```hcl
	resource "google_pubsub_topic_iam_member" "orders" {
	  topic  = google_pubsub_topic.orders.name
	  role   = "roles/pubsub.publisher"
	  member = google_service_account.shop.member
	}

	resource "google_bigquery_dataset_iam_member" "sales" {
	  dataset_id = google_bigquery_dataset.sales.dataset_id
	  role       = "roles/bigquery.dataViewer"
	  member     = "group:analysts@example.com"
	}
	```

- To give access to everyone in your company, use the member `domain:example.com`.
- To prevent this mistake everywhere, use the organization policy that restricts the domains allowed in permissions.
- If a secret or a key was open to everyone, replace it. Removing the permission does not protect the copies that were made.
- If a resource is public on purpose, such as a repository of open source images, keep it in a project that contains nothing else.
