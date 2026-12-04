Android starts an app when an NFC tag is scanned through the
[tag dispatch system](https://developer.android.com/develop/connectivity/nfc/nfc): the platform reads the tag and
sends an `NDEF_DISCOVERED`, `TECH_DISCOVERED` or `TAG_DISCOVERED` intent to the activity whose manifest intent filter
matches it, even when the app is not running. The screen does not need to be on a page of the app, and the user only
has to hold the phone near the tag.

An NFC intent filter is unrestricted when it accepts tags it was not meant for:

- `android.nfc.action.TAG_DISCOVERED` in the manifest: the activity accepts any tag, whatever its content;
- `android.nfc.action.TECH_DISCOVERED`: the activity accepts any tag of a technology (for example any `IsoDep` or
  `Ndef` tag), whatever its content;
- `android.nfc.action.NDEF_DISCOVERED` with a generic type (`*/*`, `text/*`, `text/plain`) or a URI scheme without a
  host (`http`, `https`, or a custom scheme any tag can carry).

Any tag then reaches the activity: a sticker an attacker places over a legitimate tag (on a poster, a payment
terminal, a door reader or a parking meter), or a tag or phone brought close to the victim. The tag's records arrive
in the intent's `EXTRA_NDEF_MESSAGES` and `EXTRA_TAG` extras and are fully controlled by the attacker. When the
activity performs a sensitive action from this data (opens a URL, signs in, starts a payment or a transfer, pairs a
device, changes a setting) or passes it to a dangerous API without validation, the attacker can trigger it with a
single tap.

=== "XML"
    ```xml
    <!-- Vulnerable: any NDEF tag carrying text starts the transfer screen -->
    <activity
        android:name=".TransferActivity"
        android:exported="true">
        <intent-filter>
            <action android:name="android.nfc.action.NDEF_DISCOVERED" />
            <category android:name="android.intent.category.DEFAULT" />
            <data android:mimeType="text/plain" />
        </intent-filter>
    </activity>
    ```

=== "Java"
    ```java
    public class TransferActivity extends Activity {
        @Override
        protected void onCreate(Bundle savedInstanceState) {
            super.onCreate(savedInstanceState);
            Parcelable[] messages = getIntent().getParcelableArrayExtra(NfcAdapter.EXTRA_NDEF_MESSAGES);
            NdefRecord record = ((NdefMessage) messages[0]).getRecords()[0];
            // The recipient comes from whatever tag was scanned.
            startTransfer(new String(record.getPayload(), StandardCharsets.UTF_8));
        }
    }
    ```

=== "Kotlin"
    ```kotlin
    class TransferActivity : Activity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            val messages = intent.getParcelableArrayExtra(NfcAdapter.EXTRA_NDEF_MESSAGES)
            val record = (messages!![0] as NdefMessage).records[0]
            // The recipient comes from whatever tag was scanned.
            startTransfer(String(record.payload, Charsets.UTF_8))
        }
    }
    ```
