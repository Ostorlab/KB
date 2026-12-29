**Write one rule for each kind of data, and compare the ID of the user in the request with the ID in the path.** What no rule names is closed. In these examples, everyone can read the products, and each user reads and changes only the data under their own ID:

=== "Cloud Firestore"

	```javascript
	rules_version = '2';

	service cloud.firestore {
	  match /databases/{database}/documents {
	    match /products/{productId} {
	      allow read: if true;
	    }

	    match /users/{userId}/{document=**} {
	      allow read, write: if request.auth != null && request.auth.uid == userId;
	    }
	  }
	}
	```

=== "Cloud Storage"

	```javascript
	rules_version = '2';

	service firebase.storage {
	  match /b/{bucket}/o {
	    match /products/{image} {
	      allow get: if true;
	    }

	    match /users/{userId}/{file=**} {
	      allow read, delete: if request.auth != null && request.auth.uid == userId;
	      allow create, update: if request.auth != null && request.auth.uid == userId
	                            && request.resource.size < 5 * 1024 * 1024
	                            && request.resource.contentType.matches('image/.*');
	    }
	  }
	}
	```

=== "Realtime Database"

	```json
	{
	  "rules": {
	    "products": {
	      ".read": true
	    },
	    "users": {
	      "$userId": {
	        ".read": "auth !== null && auth.uid === $userId",
	        ".write": "auth !== null && auth.uid === $userId"
	      }
	    }
	  }
	}
	```

- A login alone is not enough when everyone can create an account. `request.auth != null` then gives the data to everyone who registers.
- When visitors without a login must send something, such as a message of a contact form, let them only create it. In Cloud Firestore, allow only `create`, and check the fields and their size with `request.resource.data`. In the Realtime Database, use `".write": "!data.exists()"` for each message, and check it with `.validate`. Nobody can read, change or delete the messages of others then.
- The rules do not filter the result of a query. A query fails when it could give data that the user cannot read, so let the application ask only for the data of this user.
- Write no rule for the data that only a server uses. The Firebase Admin SDK and the server libraries do not need one, because they use the rights of a service account.
- Test the application with the emulators of Firebase (`firebase emulators:start`), and not with open rules in the project.
- Changed rules only protect the data after they are deployed, for example with `firebase deploy --only firestore:rules`, `firebase deploy --only storage` or `firebase deploy --only database`.
- If the rules were open, treat the data as published. Deploy the new rules first. Then replace the passwords and the keys that the data holds, and look for data and files that you do not recognize.
