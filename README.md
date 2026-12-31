# MunzurKeyboard

Android TV için D-pad odaklı kompakt Türkçe Q / English Q klavye.

## APK sürümleri

APK dosyaları GitHub Actions artefaktı ve GitHub Releases altında sürüm bazında listelenir. Kaynak deposuna derlenmiş APK eklenmez.

| Sürüm | versionCode | Durum | APK |
|---|---:|---|---|
| [v0.5.1](https://github.com/ergomu/MunzurKeyboard/releases/tag/v0.5.1) | 6 | Güncel regresyon düzeltmesi | [MunzurKeyboard-v0.5.1-debug.apk](https://github.com/ergomu/MunzurKeyboard/releases/download/v0.5.1/MunzurKeyboard-v0.5.1-debug.apk) |
| [v0.5.0](https://github.com/ergomu/MunzurKeyboard/releases/tag/v0.5.0) | 5 | Önceki test sürümü | [MunzurKeyboard-v0.5.0-debug.apk](https://github.com/ergomu/MunzurKeyboard/releases/download/v0.5.0/MunzurKeyboard-v0.5.0-debug.apk) |

## v0.5.1 düzeltmeleri

- Noktaya uzun basış Semboller katmanını açar ve odağı ABC tuşuna taşır; 123 tuşuna düşmez.
- Ara eyleminde, editör yalnızca "Ara" etiketi verip actionId/imeOptions sağlamadığında SEARCH eylemi gönderilir; satır sonu eklenmez.
- Klavye ilk açılışında ve pano seçim yapılmadan kapatıldığında odak G harfine döner.
- v0.5.0 yatay klavye düzeni ve 520 dp panel genişliği korunur.
- Otomatik testler, D-pad erişilebilirliği, katman geçişi, odak ve tuş geometrisini doğrular.

## Build

GitHub Actions içindeki Munzur Keyboard APK iş akışı, testDebugUnitTest ve assembleDebug görevlerini çalıştırır. Başarılı derlemede tek APK artefaktı oluşturulur ve v0.5.1 GitHub Release'e eklenir.
