To reduce the impact of the application being redistributed on third-party sites:

* __Review the listing__: open the listing URL, check whether it offers a modified build (advertised mod features, a different signing certificate, a different package id) and decide whether to act on it.
* __Request a takedown__: send a copyright (DMCA) or trademark takedown notice to the site operator and, when the site does not respond, to its hosting provider or domain registrar. Report listings that distribute malware to the hosting provider and to Google Safe Browsing.
* __Verify the app's integrity at runtime__: on Android, use the Play Integrity API to check that the app is the genuine build installed from Google Play; on iOS, use App Attest. Enforce the result on the server, not only in the client, so a modified client cannot skip the check.
* __Detect tampering in the client__: check the signing certificate, the installer package and the integrity of the code and resources, and restrict sensitive features when they do not match the official build.
* __Keep business logic on the server__: perform license, purchase and entitlement checks on the server, so unlocking a feature in a modified client gives no access to paid content.
* __Harden the binary__: apply code obfuscation and anti-tampering protections to make it harder to repackage the application.
* __Monitor regularly__: rescan for new listings after each release, since mod sites publish new versions shortly after the official one.
