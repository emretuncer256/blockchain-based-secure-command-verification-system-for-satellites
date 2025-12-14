# Blockchain-Based Secure Command Verification System for Satellites

## Proje Hakkında

Bu proje, CME0147 Bilgi Sistemleri Güvenliği dersi kapsamında geliştirilmiş bir uydu komut doğrulama sistemidir. Blockchain teknolojisi kullanılarak yer istasyonundan uyduya gönderilen komutların güvenli bir şekilde doğrulanması sağlanır.

## Özellikler

- **Kullanıcı Kimlik Doğrulama**: SHA-256 hash ile güvenli şifre doğrulama
- **AES-256 Şifreleme**: Komutların güvenli iletimi için CBC modunda şifreleme
- **Blockchain Doğrulama**: Komutların bütünlüğünü korumak için blockchain yapısı
- **Yetkisiz Erişim Tespiti**: Sahte veya değiştirilmiş komutların tespiti
- **Denetim İzi**: Tüm komutların şeffaf ve değiştirilemez kaydı

## Sistem Gereksinimleri

### Donanım
- Standart PC veya Laptop
- Önerilen: 8GB RAM, çok çekirdekli işlemci

### Yazılım
- Python 3.7 veya üzeri
- Gerekli kütüphaneler:
  - `pycryptodome` (şifreleme için)
  - `hashlib` (hash işlemleri için - Python ile birlikte gelir)
  - `getpass` (güvenli şifre girişi - Python ile birlikte gelir)

## Kurulum

1. Python'un yüklü olduğundan emin olun:
```bash
python --version
```

2. Gerekli kütüphaneyi yükleyin:
```bash
pip install pycryptodome
```

3. Projeyi indirin veya klonlayın

## Kullanım

### 1. Ana Programı Çalıştırma

```bash
python main.py
```

Ana menüden şu seçenekleri kullanabilirsiniz:
- **1**: Yer İstasyonu Kontrolünü Başlat
- **2**: Uydu Simülasyonunu Başlat
- **3**: Entegre Test Çalıştır
- **4**: Sistem Bilgilerini Görüntüle
- **5**: Çıkış

### 2. Yer İstasyonu Kullanımı

```bash
python ground_control.py
```

Varsayılan kullanıcılar:
- Kullanıcı adı: `admin` | Şifre: `admin123`
- Kullanıcı adı: `operator1` | Şifre: `op123`
- Kullanıcı adı: `operator2` | Şifre: `op456`
- Kullanıcı adı: `emre` | Şifre: `beykoz2024`

### 3. Test Senaryosu

Otomatik test çalıştırmak için main.py'den "3. Run Integrated Test" seçeneğini kullanın.

## Proje Yapısı

```
Project/
│
├── blockchain.py          # Blockchain implementasyonu
├── authentication.py      # Kullanıcı kimlik doğrulama sistemi
├── encryption.py          # AES şifreleme modülü
├── ground_control.py      # Yer istasyonu arayüzü
├── satellite.py           # Uydu simülasyonu
├── main.py               # Ana program
└── README.md             # Bu dosya
```

## Modül Açıklamaları

### blockchain.py
- `Block` sınıfı: Blockchain'deki her bir bloğu temsil eder
- `Blockchain` sınıfı: Komut zincirini yönetir
- SHA-256 hash ile blok bağlantıları
- Zincir bütünlüğü doğrulama

### authentication.py
- Kullanıcı giriş sistemi
- SHA-256 ile şifre hashleme
- Maksimum 3 deneme hakkı
- Kullanıcı yönetimi

### encryption.py
- AES-256 şifreleme (CBC modu)
- Komut şifreleme ve şifre çözme
- Base64 encoding ile veri taşıma

### ground_control.py
- Kullanıcı arayüzü
- Komut gönderme
- Blockchain yönetimi
- Komut geçmişi

### satellite.py
- Komut alma ve doğrulama
- Şifre çözme
- Blockchain ile doğrulama
- Güvenlik olayı kaydı

## Güvenlik Özellikleri

1. **Kimlik Doğrulama**: Sadece yetkili kullanıcılar komut gönderebilir
2. **Şifreleme**: Tüm komutlar AES-256 ile şifrelenir
3. **Bütünlük Kontrolü**: Blockchain ile komut değişikliği tespit edilir
4. **Denetim İzi**: Tüm işlemler kaydedilir
5. **Yetkisiz Erişim Tespiti**: Sahte komutlar reddedilir

## Test Senaryoları

Sistem aşağıdaki test senaryolarını içerir:

1. **Normal Komut Testi**: Geçerli bir komutun başarıyla çalıştırılması
2. **Yetkisiz Komut Testi**: Blockchain'de olmayan komutun reddedilmesi
3. **Değiştirilmiş Komut Testi**: Hash uyuşmazlığı tespiti
4. **Blockchain Bütünlük Testi**: Zincir doğruluğunun kontrolü

## Örnek Kullanım

```python
# Yer istasyonundan komut gönderme
1. Giriş yap (admin/admin123)
2. "Send Command to Satellite" seçeneğini seç
3. Komutu gir: "ROTATE_ANTENNA_45_DEGREES"
4. Komut şifrelenir ve blockchain'e eklenir
5. Uydu komutu doğrular ve çalıştırır
```

## Sınırlamalar

- Sistem simülasyon amaçlıdır, gerçek uydu donanımına bağlı değildir
- Blockchain basitleştirilmiştir, tam dağıtık konsensüs modeli içermez
- Şifreleme ve kimlik doğrulama mekanizmaları temel seviyededir
- Gerçek zamanlı yüksek performans için optimize edilmemiştir

## Geliştirme Modeli

Proje, **Incremental Software Development Model** kullanılarak geliştirilmiştir:
1. Blockchain oluşturma ve blok bağlama
2. Kullanıcı kimlik doğrulama sistemi
3. Şifreleme modülü
4. Uydu tarafı komut doğrulama
5. Simülasyon testi ve güvenlik doğrulama

## Katkıda Bulunanlar

- Emre Tuncer (2104010012)
- Damla Çakcı (2104010006)
- Mehmet Emre Çelik (2104010020)
- Mehmet Efe Yabacıoğlu (2104010040)
- Umut Fatih Bozkurt (2104010062)

## Lisans

Bu proje eğitim amaçlı geliştirilmiştir.
CME0147 Information Systems Security Course Project
Beykoz Üniversitesi - 2025

## İletişim

Proje Lideri: emretuncer@ogrenci.beykoz.edu.tr
