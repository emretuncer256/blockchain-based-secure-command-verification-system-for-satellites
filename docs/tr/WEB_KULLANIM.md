# Web Arayüzü Nasıl Çalıştırılır?

## Hızlı Başlangıç

### 1. Web Sunucusunu Başlat

```bash
cd "d:\Yedek\Masa üstü\digitalmarketingproject\Project"
python web_app.py
```

### 2. Tarayıcıda Aç

Sunucu başladıktan sonra tarayıcınızda şu adresi açın:

```
http://localhost:5000
```

### 3. Giriş Yap

**Varsayılan Kullanıcı:**
- Kullanıcı Adı: `admin`
- Şifre: `admin123`

## Özellikler

### 🎮 Ana Ekran
- **İstatistikler**: Toplam blok sayısı, blockchain durumu, uydu durumu
- **Komut Merkezi**: Uyduya komut gönderme
- **Blockchain Görüntüleyici**: Tüm blokları gerçek zamanlı görüntüleme
- **Uydu Durumu**: Çalıştırılan komutları izleme

### 🚀 Komut Gönderme
1. Sol panelde komut girin veya hızlı komutlardan birini seçin
2. "Send Command" butonuna tıklayın
3. Komut otomatik olarak:
   - Şifrelenir (AES-256)
   - Blockchain'e eklenir
   - Uydu tarafından doğrulanır
   - Çalıştırılır

### ⛓️ Blockchain Görüntüleme
- Sağ panelde tüm blokları görebilirsiniz
- Her blok için:
  - Blok numarası
  - Zaman damgası
  - Komut
  - Kullanıcı
  - Hash değeri
- "Refresh" butonu ile yenileyin
- "Verify Blockchain Integrity" ile bütünlüğü kontrol edin

### 📊 Gerçek Zamanlı Güncelleme
- İstatistikler her 5 saniyede otomatik güncellenir
- Yeni komut gönderdiğinizde tüm paneller anında güncellenir

## Örnek Komutlar

```
ROTATE_ANTENNA_45_DEGREES
CAPTURE_IMAGE_SECTOR_A
TRANSMIT_DATA_PACKAGE_1
ADJUST_ORBIT_ALTITUDE_500KM
ACTIVATE_SOLAR_PANELS
CALIBRATE_SENSORS
```

## Sunumu Nasıl Yaparsınız?

### Senaryo 1: Temel Demo
1. Web uygulamasını başlatın
2. Giriş yapın (admin/admin123)
3. Bir komut gönderin
4. Blockchain'de bloğun oluştuğunu gösterin
5. Blockchain bütünlüğünü doğrulayın

### Senaryo 2: Detaylı Sunum
1. **Giriş Ekranı**: Güvenlik özelliklerini açıklayın
2. **Dashboard**: İstatistikleri gösterin
3. **Komut Gönderme**: 3-4 farklı komut gönderin
4. **Blockchain**: Blokların nasıl bağlandığını gösterin
5. **Doğrulama**: Blockchain bütünlüğünü test edin
6. **Uydu Durumu**: Çalıştırılan komutları gösterin

## Önemli Notlar

- Web sunucusu çalışırken terminal penceresi açık kalmalı
- Sunucuyu durdurmak için terminal'de `Ctrl+C` yapın
- Birden fazla tarayıcı sekmesinden erişebilirsiniz
- Her kullanıcı kendi oturumuna sahiptir

## Sorun Giderme

### "Address already in use" hatası
Port 5000 kullanımda. `web_app.py` dosyasında portu değiştirin:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # 5001 veya başka bir port
```

### Sayfa açılmıyor
- Sunucunun çalıştığından emin olun
- `http://localhost:5000` adresini kontrol edin
- Firewall ayarlarını kontrol edin

### Komut gönderilmiyor
- Giriş yaptığınızdan emin olun
- Tarayıcı konsolunu kontrol edin (F12)
- Sunucu terminalinde hata mesajlarına bakın

## Terminal vs Web Arayüzü

### Terminal Versiyonu
```bash
python main.py
```
- Basit, hızlı
- Siyah ekran
- Metin tabanlı

### Web Arayüzü (ÖNERİLEN)
```bash
python web_app.py
```
- Modern, görsel
- Renkli, animasyonlu
- Daha etkileyici sunum
- Gerçek zamanlı güncelleme

## Ekran Görüntüsü İpuçları

Sunumda göstermek için:
1. Tam ekran yapın (F11)
2. Zoom seviyesini ayarlayın (Ctrl + veya Ctrl -)
3. Birkaç komut gönderin
4. Blockchain'i gösterin
5. Doğrulama yapın

---

**İyi sunumlar! 🚀**
