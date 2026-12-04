Only let the tags meant for the app start it, and treat every tag as untrusted input:

- Restrict `NDEF_DISCOVERED` filters to a MIME type of your own (`application/vnd.<company>.<type>`) or to an `https`
  URI on a host you own, verified with [Android App Links](https://developer.android.com/training/app-links/verify-android-applinks).
  Do not declare `TAG_DISCOVERED` in the manifest, and avoid broad `TECH_DISCOVERED` lists.
- When a tag is only needed on one screen, read it with
  [foreground dispatch or reader mode](https://developer.android.com/develop/connectivity/nfc/advanced-nfc) while that
  screen is shown, instead of a manifest filter.
- Validate the tag's content (format, length, allowed values) and authenticate it when it matters, for example with a
  signature over the payload checked against a key the app trusts.
- Ask the user to confirm before any sensitive action started from a tag: a payment, a transfer, a sign-in, a pairing
  or a settings change.

=== "XML"
    ```xml
    <activity
        android:name=".TransferActivity"
        android:exported="true">
        <intent-filter>
            <action android:name="android.nfc.action.NDEF_DISCOVERED" />
            <category android:name="android.intent.category.DEFAULT" />
            <data android:mimeType="application/vnd.example.transfer" />
        </intent-filter>
    </activity>
    ```
