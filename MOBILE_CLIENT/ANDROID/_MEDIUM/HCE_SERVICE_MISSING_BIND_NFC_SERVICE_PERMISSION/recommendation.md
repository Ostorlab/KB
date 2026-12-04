Declare every HCE service (`HostApduService`, `OffHostApduService`, `HostNfcFService`) with the
`android.permission.BIND_NFC_SERVICE` permission, so that only the platform NFC service can bind to it:

=== "XML"
    ```xml
    <service
        android:name=".PaymentCardService"
        android:exported="true"
        android:permission="android.permission.BIND_NFC_SERVICE">
        <intent-filter>
            <action android:name="android.nfc.cardemulation.action.HOST_APDU_SERVICE" />
        </intent-filter>
        <meta-data
            android:name="android.nfc.cardemulation.host_apdu_service"
            android:resource="@xml/apduservice" />
    </service>
    ```

In addition:

- Do not return sensitive card data before the card's own protocol has authenticated the terminal: use the
  cryptograms and session keys of the card scheme instead of static data.
- Keep the card's secrets out of the service's static responses: store keys in the Android Keystore or a secure
  element, and use tokens that are useless outside one transaction.
- Use `CardEmulation.isDefaultServiceForCategory()` and `setPreferredService()` so the payment service only answers
  when the user chose it.
