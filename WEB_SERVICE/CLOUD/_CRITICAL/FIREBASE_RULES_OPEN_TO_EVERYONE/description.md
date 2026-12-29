The web and mobile applications of a Firebase project send their requests directly to Cloud Firestore, Cloud Storage and the Realtime Database, without a server in between. **Only the security rules of the project decide who can read and change the data.** The ID of the project and its API key are not secret, because they are in every copy of the application. So everyone on the internet can send requests too.

These rules accept the requests of everyone, without a login:

- `allow read` or `allow write`, without a condition or with `if true`, in the rules of Cloud Firestore and Cloud Storage. A rule can also have only a part of them: `get` and `list` are parts of `read`, and `create`, `update` and `delete` are parts of `write`.
- `".read": true` or `".write": true` in the rules of the Realtime Database.
- The test mode of Firebase, which lets everyone in until a given date. In Cloud Firestore and Cloud Storage, it is `request.time < timestamp.date(2030, 1, 31)`. In the Realtime Database, it is `now < 1896048000000`. There, `now` is the current time in milliseconds since 1970, so this is the same date. After this date, the application itself has no access anymore.

An open `read` is only fine for data that is public on purpose, such as the products of a shop. An open `write` is never fine, because it lets everyone change or delete the data.

An attacker finds the ID of the project in the application. A website has it in its `firebaseConfig`, an iOS application in its `GoogleService-Info.plist`, and an Android application in its resources, where the build puts the values of `google-services.json`. Then the attacker can:

- Copy the open data, for example the names, the addresses and the messages of all the users.
- Change it, for example the price of a product, the role of an account, or a file that the application gives to its users.
- Delete it, or fill the database and the storage. In a paid plan, the owner of the project pays for what others store and read there.

A stricter rule for one part of the data does not help. In Cloud Firestore and Cloud Storage, a request is accepted as soon as one of the rules that match its path accepts it. In the Realtime Database, the rules below a path cannot take away a right that this path gives.

The following rules give all the data to everyone:

=== "Cloud Firestore"

	```javascript
	rules_version = '2';

	service cloud.firestore {
	  match /databases/{database}/documents {
	    match /{document=**} {
	      allow read, write: if true;
	    }
	  }
	}
	```

=== "Cloud Storage"

	```javascript
	rules_version = '2';

	service firebase.storage {
	  match /b/{bucket}/o {
	    match /{allPaths=**} {
	      allow read, write;
	    }
	  }
	}
	```

=== "Realtime Database"

	```json
	{
	  "rules": {
	    ".read": true,
	    ".write": true
	  }
	}
	```
