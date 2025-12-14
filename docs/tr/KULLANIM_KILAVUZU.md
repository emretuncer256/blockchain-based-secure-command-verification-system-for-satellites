# Blockchain-Based Secure Command Verification System
# Kullanım Kılavuzu

## Hızlı Başlangıç

### 1. Kurulum

```bash
# Gerekli kütüphaneyi yükleyin
pip install pycryptodome
```

### 2. Sistemi Çalıştırma

#### Seçenek A: Ana Program (Önerilen)
```bash
python main.py
```

Ana menüden:
- **1**: Yer İstasyonu Kontrolü (komut gönderme)
- **2**: Uydu Simülasyonu
- **3**: Otomatik Test (Demo)
- **4**: Sistem Bilgileri
- **5**: Çıkış

#### Seçenek B: Otomatik Test
```bash
python demo_test.py
```
Tüm sistem özelliklerini otomatik olarak test eder.

#### Seçenek C: Sadece Yer İstasyonu
```bash
python ground_control.py
```

### 3. Giriş Bilgileri

Varsayılan kullanıcılar:

| Kullanıcı Adı | Şifre      | Rol       |
|---------------|------------|-----------|
| admin         | admin123   | Yönetici  |
| operator1     | op123      | Operatör  |
| operator2     | op456      | Operatör  |
| emre          | beykoz2024 | Öğrenci   |

### 4. Örnek Komutlar

Uyduya gönderebileceğiniz örnek komutlar:

```
ROTATE_ANTENNA_45_DEGREES
CAPTURE_IMAGE_SECTOR_A
TRANSMIT_DATA_PACKAGE_1
ADJUST_ORBIT_ALTITUDE_500KM
ACTIVATE_SOLAR_PANELS
CALIBRATE_SENSORS
DOWNLOAD_TELEMETRY_DATA
SWITCH_TO_BACKUP_SYSTEM
```

## Detaylı Kullanım

### Yer İstasyonu Kullanımı

1. **Giriş Yapma**
   - Kullanıcı adı ve şifre girin
   - Maksimum 3 deneme hakkı var

2. **Komut Gönderme**
   - Ana menüden "1. Send Command to Satellite" seçin
   - Komutu yazın
   - Sistem otomatik olarak:
     * Komutu AES-256 ile şifreler
     * Blockchain'e yeni blok ekler
     * Uyduya iletir

3. **Blockchain Görüntüleme**
   - Ana menüden "2. View Blockchain Ledger" seçin
   - Tüm komut geçmişini görürsünüz

4. **Bütünlük Kontrolü**
   - Ana menüden "3. Verify Blockchain Integrity" seçin
   - Blockchain'in değiştirilip değiştirilmediğini kontrol eder

### Test Senaryoları

Demo test (`demo_test.py`) 5 farklı test içerir:

1. **Blockchain Testi**: Blok oluşturma ve zincir bütünlüğü
2. **Kimlik Doğrulama Testi**: Kullanıcı giriş kontrolü
3. **Şifreleme Testi**: AES şifreleme/çözme
4. **Entegre Sistem Testi**: Uçtan uca komut gönderme
5. **Güvenlik Testi**: Yetkisiz erişim ve değiştirme tespiti

## Güvenlik Özellikleri

### 1. Kimlik Doğrulama
- SHA-256 ile şifre hashleme
- Maksimum 3 giriş denemesi
- Güvenli şifre girişi (görünmez)

### 2. Şifreleme
- AES-256 bit şifreleme
- CBC modu
- Rastgele IV (Initialization Vector)
- Base64 encoding

### 3. Blockchain Doğrulama
- SHA-256 hash zincirleme
- Değiştirme tespiti
- Bütünlük kontrolü
- Denetim izi

### 4. Güvenlik Senaryoları

#### Senaryo 1: Geçerli Komut
```
✓ Kullanıcı giriş yapar
✓ Komut şifrelenir
✓ Blockchain'e eklenir
✓ Uydu doğrular ve çalıştırır
```

#### Senaryo 2: Yetkisiz Komut
```
✗ Komut blockchain'de yok
✗ Uydu reddeder
✗ Güvenlik logu oluşturulur
```

#### Senaryo 3: Değiştirilmiş Komut
```
✗ Hash uyuşmazlığı tespit edilir
✗ Uydu reddeder
✗ Güvenlik logu oluşturulur
```

## Proje Yapısı

```
Project/
│
├── blockchain.py          # Blockchain implementasyonu
│   ├── Block sınıfı       # Tek bir blok
│   └── Blockchain sınıfı  # Zincir yönetimi
│
├── authentication.py      # Kimlik doğrulama
│   └── AuthenticationSystem sınıfı
│
├── encryption.py          # Şifreleme
│   └── EncryptionSystem sınıfı
│
├── ground_control.py      # Yer istasyonu
│   └── GroundControl sınıfı
│
├── satellite.py           # Uydu simülasyonu
│   └── SatelliteSimulation sınıfı
│
├── main.py               # Ana program
├── demo_test.py          # Otomatik test
├── README.md             # Dokümantasyon
├── USAGE_GUIDE.md        # Bu dosya
└── requirements.txt      # Bağımlılıklar
```

## Performans Metrikleri

Test sonuçlarından (demo_test.py):

- **Toplam Test Süresi**: ~9 saniye
- **Başarı Oranı**: %100
- **Şifreleme Süresi**: <1 ms
- **Doğrulama Süresi**: <1 ms
- **Blok Ekleme**: Anında

## Sık Sorulan Sorular

### S: Gerçek bir uyduya bağlanabilir miyim?
C: Hayır, bu bir simülasyon projesidir. Eğitim amaçlıdır.

### S: Blockchain gerçek mi?
C: Evet, basitleştirilmiş bir blockchain implementasyonudur. Konsensüs mekanizması yoktur.

### S: Şifreleme güvenli mi?
C: AES-256 endüstri standardıdır, ancak bu proje eğitim amaçlıdır.

### S: Yeni kullanıcı ekleyebilir miyim?
C: Evet, `authentication.py` dosyasındaki `users` sözlüğüne ekleyebilirsiniz.

### S: Blockchain'i sıfırlayabilir miyim?
C: Evet, programı yeniden başlatın. Blockchain bellektedir.

## Sorun Giderme

### Problem: "ModuleNotFoundError: No module named 'Crypto'"
**Çözüm**: 
```bash
pip install pycryptodome
```

### Problem: "UnicodeEncodeError"
**Çözüm**: Windows terminal encoding sorunudur. `demo_test.py` UTF-8 destekler.

### Problem: Giriş yapamıyorum
**Çözüm**: Varsayılan kullanıcıları kullanın (admin/admin123)

### Problem: Blockchain geçersiz diyor
**Çözüm**: Bu normal bir hata değil. Kodda değişiklik yapıldıysa kontrol edin.

## İletişim ve Destek

Proje Ekibi:
- Emre Tuncer (Lider): emretuncer@ogrenci.beykoz.edu.tr
- Damla Çakcı: damlacakci@ogrenci.beykoz.edu.tr
- Mehmet Emre Çelik: mehmetemrecelik@ogrenci.beykoz.edu.tr
- Mehmet Efe Yabacıoğlu: mehmetefeyabacioglu@ogrenci.beykoz.edu.tr
- Umut Fatih Bozkurt: umutfatihbozkurt@ogrenci.beykoz.edu.tr

Ders: CME0147 Information Systems Security
Kurum: Beykoz Üniversitesi
Yıl: 2024

## Lisans

Bu proje eğitim amaçlı geliştirilmiştir.
