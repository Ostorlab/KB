Google Cloud gives permissions to members. Two special members mean **everyone**:

- `allUsers`: anyone on the internet, without an account.
- `allAuthenticatedUsers`: anyone with a Google account, not only the accounts of your organization. This name is often misunderstood. Creating a Google account is free, so it protects almost nothing.

The effect depends on the resource. For example, an attacker can:

- Read the tables of a BigQuery dataset, or a secret of Secret Manager.
- Publish messages in a Pub/Sub topic, which your applications then treat as their own.
- Decrypt data with a Cloud KMS key.
- Open an application that Identity-Aware Proxy should protect.
- Download the images of an Artifact Registry repository, with the code and the configuration they contain.

The following configurations give permissions to everyone:

=== "Terraform"

	```hcl
	resource "google_pubsub_topic_iam_member" "orders" {
	  topic  = google_pubsub_topic.orders.name
	  role   = "roles/pubsub.publisher"
	  member = "allUsers"
	}

	resource "google_bigquery_dataset_iam_member" "sales" {
	  dataset_id = google_bigquery_dataset.sales.dataset_id
	  role       = "roles/bigquery.dataViewer"
	  member     = "allAuthenticatedUsers"
	}
	```
