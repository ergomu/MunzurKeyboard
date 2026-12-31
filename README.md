# MunzurKeyboard

Android TV için D-pad odaklı kompakt Türkçe Q / English Q klavye.

## APK sürümleri

APK dosyaları GitHub Actions artefaktı olarak ve sürüm bazlı GitHub Releases bölümünde listelenir. APK'ları normal kaynak geçmişine eklemek yerine Releases altında tutuyoruz.

| Sürüm | versionCode | Durum | APK |
|---|---:|---|---|
| [v0.5.0](https://github.com/ergomu/MunzurKeyboard/releases/tag/v0.5.0) | 5 | Güncel test sürümü | [MunzurKeyboard-v0.5.0-debug.apk](https://github.com/ergomu/MunzurKeyboard/releases/download/v0.5.0/MunzurKeyboard-v0.5.0-debug.apk) |

## v0.5.0 değişiklikleri

- İngilizce Space tuşu X tuşunun sol hizasından N tuşunun sağ hizasına uzatıldı.
- Alt sıradaki yatay tuş dağılımı yeniden düzenlendi.
- 123 ve nokta tuşlarının konumları değiştirildi.
- Noktaya uzun basış harf katmanını açar ve odağı ABC tuşuna taşır.
- Panelin yatay genişliği 560 dp'den 520 dp'ye düşürüldü; tuş yüksekliği 42 dp olarak korundu.
- D-pad gezinmesi ve geometri testleri derleme öncesinde çalıştırılır.

## Build

GitHub Actions içindeki Munzur Keyboard APK iş akışı, testDebugUnitTest ve assembleDebug görevlerini çalıştırır. Başarılı derlemede tek APK sürüm artefaktı oluşturulur ve v0.5.0 GitHub Release'e eklenir.
