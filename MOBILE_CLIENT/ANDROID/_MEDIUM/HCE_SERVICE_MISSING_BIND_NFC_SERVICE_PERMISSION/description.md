Host Card Emulation (HCE) lets an Android app act as a contactless card: a payment card, a transport ticket, an
access badge or a loyalty card. The app implements a
[`HostApduService`](https://developer.android.com/reference/android/nfc/cardemulation/HostApduService) (or an
`OffHostApduService` / `HostNfcFService`), and when the phone is held to a reader, the platform NFC service binds to
it and forwards the reader's APDU commands to `processCommandApdu()`. The service's responses can carry card
numbers, payment tokens, ticket data or badge credentials.

Android requires every HCE service to be declared with
`android:permission="android.permission.BIND_NFC_SERVICE"`. The
[`BIND_NFC_SERVICE`](https://developer.android.com/reference/android/Manifest.permission#BIND_NFC_SERVICE)
permission can only be held by the system, so it guarantees that only the platform NFC service can bind to the
card. When the permission is missing:

- the service is a regular exported service: its `android.nfc.cardemulation.action.HOST_APDU_SERVICE` intent filter
  exports it, and any app installed on the device can bind to it and send it APDU commands through the service's
  `Messenger`, outside any NFC transaction and without the user holding the phone to a reader;
- a malicious app can then read what the emulated card answers to a terminal, replay the card's exchanges, or drive
  the card's logic (balance, ticket validation, badge challenge) as if it were a reader;
- the platform also refuses to register the service for card emulation, so the feature silently fails for the user.

=== "XML"
    ```xml
    <!-- Vulnerable: no android:permission, any app can bind to the card -->
    <service
        android:name=".PaymentCardService"
        android:exported="true">
        <intent-filter>
            <action android:name="android.nfc.cardemulation.action.HOST_APDU_SERVICE" />
        </intent-filter>
        <meta-data
            android:name="android.nfc.cardemulation.host_apdu_service"
            android:resource="@xml/apduservice" />
    </service>
    ```

=== "Java"
    ```java
    // Any app can bind to the exported service and get this response, which only a reader should see.
    public class PaymentCardService extends HostApduService {
        @Override
        public byte[] processCommandApdu(byte[] commandApdu, Bundle extras) {
            return CardStore.readRecord(commandApdu);
        }

        @Override
        public void onDeactivated(int reason) {
        }
    }
    ```

=== "Kotlin"
    ```kotlin
    // Any app can bind to the exported service and get this response, which only a reader should see.
    class PaymentCardService : HostApduService() {
        override fun processCommandApdu(commandApdu: ByteArray, extras: Bundle?): ByteArray =
            CardStore.readRecord(commandApdu)

        override fun onDeactivated(reason: Int) {}
    }
    ```
