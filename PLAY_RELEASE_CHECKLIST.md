# Google Play Release Checklist — Munzur Keyboard

> Current candidate: repository v0.5.1 / versionCode 6. Existing published GitHub artifact is a debug APK and is not a Play production package.

## Completed in this preparation
- [x] Draft app title, short description and full description.
- [x] Documented the currently stated feature set.
- [x] Identified that the existing CI workflows build debug APKs only.
- [x] Recorded the need to audit privacy, permissions and third-party licenses before making declarations.

## Required before Play submission

### Source and build
- [ ] Select one canonical source archive and one versioning scheme. Current workflows are inconsistent: one builds v0.5.2 from a Release ZIP; the other builds v0.5.1 from the repository ZIP plus a patch script.
- [ ] Inspect the actual AndroidManifest.xml, app/build.gradle.kts, resources and all runtime permissions.
- [ ] Confirm applicationId, versionCode, versionName, minSdk, targetSdk and supported TV features on the exact source to be released.
- [ ] Confirm the Android TV target API requirement in Play Console at submission time. Do not blindly raise targetSdk without compatibility testing.
- [ ] Add a reproducible bundleRelease CI workflow.
- [ ] Configure release signing using a user-controlled upload key stored as protected CI secrets. Never commit keystore files or passwords.
- [ ] Build and validate the signed .aab; retain its SHA-256 and build provenance.
- [ ] Test installation/update and IME selection on physical Android TV hardware.

### Privacy and policy
- [ ] Audit network permissions, SDKs, analytics, crash reporting, logs, backup rules and data storage.
- [ ] Trace clipboard history lifecycle and determine exactly what is stored, where, for how long, and whether anything leaves the device.
- [ ] Prepare a privacy policy that matches verified app behavior; host it at a public HTTPS webpage.
- [ ] Add an in-app route to the privacy policy.
- [ ] Complete the Play Console Data safety form from the audit results, not assumptions.
- [ ] Review the latest Google Play policies applicable to keyboard/IME apps and sensitive user-entered text.
- [ ] Resolve app/source/dependency license and attribution obligations. The repository currently has no root LICENSE or NOTICE.

### Store assets and listing
- [ ] Finalize 512×512 PNG app icon.
- [ ] Create 1024×500 feature graphic with no fabricated ratings, install counts or endorsements.
- [ ] Capture genuine Android TV screenshots from the release candidate.
- [ ] Complete content rating questionnaire, target audience and app access declarations as applicable.
- [ ] Add support contact and privacy policy URL in Play Console.
- [ ] Verify Turkish and English listing text and metadata limits.

### Release operations
- [ ] Create/verify Play Console app record and Play App Signing enrollment.
- [ ] Upload signed AAB to an internal testing track.
- [ ] Resolve pre-launch report issues and test on representative Android TV devices.
- [ ] Complete required declarations and submit for review.

## Current blockers
1. Source ZIP has not yet been extracted and inspected in this workflow.
2. No release AAB or production signing configuration exists in the inspected CI workflows.
3. Privacy/data-safety declarations cannot be completed without source and behavior audit.
4. Icon/feature graphic/screenshot asset package is not finalized.
5. Play Console account access and app record status are not verified.