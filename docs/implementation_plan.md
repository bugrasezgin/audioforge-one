# 🎛️ USB Ses Kartı Projesi — Proje Planı & Ekip Yapısı

> **Referans Ürün:** Focusrite Scarlett 2i2 Gen 4  
> **Proje Adı:** AudioForge USB-C Interface  
> **Hedef:** Pazardaki eksiklikleri gidererek rekabetçi, yüksek kaliteli bir USB ses kartı geliştirmek

---

## 🔍 Bölüm 1: Focusrite Scarlett 2i2 Gen 4 Analizi

### ✅ En İyi Yönler (Güçlü Noktalar)

| # | Özellik | Açıklama |
|---|---------|----------|
| 1 | **Preamp Kalitesi** | EIN (Equivalent Input Noise) değeri –129 dBu ile sektörün en sessiz preamplarından biri |
| 2 | **Air Modu** | Focusrite'ın ISA transformer sesini dijital olarak simüle eden Air özelliği, ses parlaklığını artırıyor |
| 3 | **Auto Gain** | Mikrofon kazancını otomatik ayarlayan özellik; acemi kullanıcılar için büyük kolaylık |
| 4 | **Clip Safe** | Kayıt sırasında ani pik geldiğinde ikinci bir buffer'dan yakalama yaparak klibi önlüyor |
| 5 | **USB-C Bağlantı** | Düşük gecikme (round-trip latency ~3ms @ 96kHz), modern cihazlarla tam uyumluluk |
| 6 | **24-bit / 192kHz** | Stüdyo kalitesinde çözünürlük |
| 7 | **Kompakt Tasarım** | Masa üstü kullanım için ideal boyut ve ağırlık |
| 8 | **Sürücü Stabilitesi** | Windows/macOS için olgunlaşmış sürücüler, düşük hata oranı |
| 9 | **Yazılım Paketi** | Ableton Lite, Pro Tools Intro, eklenti paketleri dahil |
| 10 | **Fiyat/Performans** | ~200-250 USD aralığında güçlü özellikler |

---

### ❌ En Kötü Yönler (Zayıf Noktalar — Fırsatlarımız)

| # | Sorun | Detay | Bizim Çözümümüz |
|---|-------|-------|-----------------|
| 1 | **MIDI I/O Yok** | 2i2'de hiç MIDI girişi/çıkışı yok, ayrı adaptör gerekiyor | Yerleşik MIDI IN/OUT ekle |
| 2 | **Sadece 2 Giriş** | Aynı anda 2'den fazla kaynak kaydedemezsin | 4 giriş (2x XLR+TRS combo + 2x enstrüman) hedefle |
| 3 | **Plastik Gövde** | Üst kapak kaliteli hissettirmiyor, köşeler çabuk aşınıyor | Tam metal (anodize alüminyum) gövde |
| 4 | **Yazılım Karmaşası** | Focusrite Control uygulaması arayüzü sezgisel değil | Sade, modern companion app |
| 5 | **Donanım DSP Yok** | Tüm işlemler host CPU'da yapılıyor | FPGA veya DSP yongası ile cihaz üstü EQ/reverb |
| 6 | **Kulaklık Çıkışı Kalitesi** | Kulaklık amp'ı güçsüz, yüksek empedanslı kulaklıkları yeterince sürmüyor | Ayrı, güçlü kulaklık amp devresi |
| 7 | **Tek Kulaklık Çıkışı** | Müzisyen + prodüktör aynı anda izleyemiyor | 2 bağımsız kulaklık çıkışı |
| 8 | **Loopback Kısıtları** | Loopback ayarları kısıtlı ve sezgisel değil | Esnek software-controlled routing matrix |
| 9 | **Linux Desteği Zayıf** | Resmi Linux desteği yok, class-compliant modda sınırlı çalışıyor | USB Audio Class 2.0 compliant (sürücüsüz Linux) |
| 10 | **Güç Yönetimi** | Bus-powered modda bazı preamp değerleri düşüyor | Hybrid güç: USB-C PD + opsiyonel DC |

---

## 👥 Bölüm 2: Proje Ekip Yapısı

### Ekip Genel Bakış

```
                    ┌─────────────────────────┐
                    │   PROJE YÖNETİCİSİ (PM) │
                    │       [1 Kişi]           │
                    └────────────┬────────────┘
           ┌─────────────────────┼──────────────────────┐
           │                     │                      │
   ┌───────▼──────┐    ┌─────────▼───────┐    ┌────────▼───────┐
   │  DONANIM     │    │   YAZILIM &     │    │   ÜRÜN &       │
   │  GRUBU       │    │   FİRMWARE      │    │   KALİTE       │
   │  [4 Kişi]    │    │   GRUBU         │    │   GRUBU        │
   └──────────────┘    │   [3 Kişi]      │    │   [3 Kişi]     │
                       └─────────────────┘    └────────────────┘

   TOPLAM: 11 Kişi
```

---

### 📋 Ekip Üyeleri & Rolleri

#### 🎯 Proje Yönetimi (1 Kişi)

| Rol | Sorumluluk |
|-----|-----------|
| **Proje Müdürü (PM)** | Tüm gruplar arası koordinasyon, zaman çizelgesi, bütçe, milestone takibi, tedarikçi ilişkileri, risk yönetimi |

---

#### 🔧 Donanım Grubu (4 Kişi)

| Rol | Sorumluluk |
|-----|-----------|
| **Analog Devre Mühendisi** | Preamp devreleri (XLR/TRS), phantom power (+48V), sinyal yolu tasarımı, gürültü optimizasyonu, kulaklık amp |
| **Dijital/Mixed-Signal Mühendisi** | ADC/DAC seçimi ve entegrasyonu, FPGA/DSP yonga tasarımı, USB-C controller (USB Audio Class 2.0), güç yönetimi IC'leri |
| **PCB Tasarım Mühendisi** | 4-6 katmanlı PCB layout, sinyal bütünlüğü, EMC/EMI filtreleme, DFM (üretim için tasarım) |
| **Mekanik & Endüstriyel Tasarımcı** | Alüminyum gövde tasarımı, panel layout, knob/buton mekaniği, termal yönetim, UX ergonomisi |

---

#### 💻 Yazılım & Firmware Grubu (3 Kişi)

| Rol | Sorumluluk |
|-----|-----------|
| **Firmware Mühendisi** | USB Audio Class 2.0 protokolü, MCU firmware (bootloader, gain control, routing matrix), MIDI protokolü, FPGA/DSP programlama |
| **Sürücü & Platform Mühendisi** | Windows WASAPI/ASIO sürücüsü, macOS Core Audio, Linux class-compliant doğrulama, firmware update mekanizması |
| **Masaüstü Uygulama Geliştirici** | Companion app (Windows/macOS), routing matrix GUI, EQ/efekt arayüzü, gain/metering ekranları |

---

#### 🧪 Ürün & Kalite Grubu (3 Kişi)

| Rol | Sorumluluk |
|-----|-----------|
| **Ürün Yöneticisi (PO)** | Kullanıcı hikâyeleri, rakip analizi, özellik önceliklendirme, pazar araştırması, fiyatlandırma stratejisi |
| **Test & Doğrulama Mühendisi** | Elektriksel testler (THD+N, frekans yanıtı, EIN ölçümü), EMC pre-compliance, yazılım QA, kullanıcı kabul testleri |
| **Tedarik Zinciri / Satınalma** | Kritik bileşen temini (ADC/DAC, FPGA, konnektörler), tedarikçi değerlendirmesi, BOM optimizasyonu, üretici ile ilişki |

---

## 📅 Bölüm 3: Proje Zaman Çizelgesi

**Toplam Süre: 18 Ay**

```
AY  1   2   3   4   5   6   7   8   9   10  11  12  13  14  15  16  17  18
    ├───────────┤   ├───────────┤   ├───────────┤   ├───────────┤   ├───┤
    FAZA 1      │   FAZA 2      │   FAZA 3      │   FAZA 4      │   FAZA 5
    Araştırma   │   Prototip    │   Alpha       │   Beta        │   Launch
    & Tasarım   │   Geliştirme  │   Doğrulama   │   Test        │
```

### Faz Detayları

| Faz | Süre | Odak | Çıktı |
|-----|------|------|-------|
| **Faz 1** — Araştırma & Kavram Tasarımı | Ay 1–3 | Rakip analizi, spesifikasyon belirleme, mimari tasarım, bileşen seçimi | Teknik Spesifikasyon Belgesi, Blok Diagram, BOM taslağı |
| **Faz 2** — Prototip Geliştirme | Ay 4–7 | PCB tasarım & üretim, firmware v0.1, mekanik prototip, ilk elektriksel testler | Çalışan elektriksel prototip (breadboard → PCB Rev A) |
| **Faz 3** — Alpha Doğrulama | Ay 8–10 | Sinyal kalitesi ölçümleri, USB stabilite, sürücü geliştirme, PCB Rev B | Spesifikasyonları karşılayan Alpha birimi, sürücü v0.5 |
| **Faz 4** — Beta & Uyumluluk Testleri | Ay 11–16 | EMC pre-compliance, uzun süreli stabilite, companion app tamamlama, beta kullanıcı testi | CE/FCC uyumluluk, üretim-hazır tasarım (PCB Rev C) |
| **Faz 5** — Seri Üretim & Lansman | Ay 17–18 | Pilot seri üretim, son kalite kontrolü, lojistik, pazarlama materyalleri | Satışa hazır ürün |

---

## 📊 Bölüm 4: Sorumluluk Matrisi (RACI)

| Görev | PM | Analog | Dijital | PCB | Mekanik | FW | Sürücü | App | PO | Test | Tedarik |
|-------|----|----|----|----|----|----|----|----|----|----|-----|
| Teknik Spec | A | R | R | C | C | C | C | C | R | C | C |
| Analog Devre | I | **R/A** | C | C | I | I | I | I | I | C | I |
| PCB Layout | I | C | C | **R/A** | C | I | I | I | I | C | I |
| Firmware | I | C | R | I | I | **R/A** | C | I | I | C | I |
| USB Driver | I | I | C | I | I | C | **R/A** | C | I | C | I |
| Companion App | I | I | I | I | I | C | C | **R/A** | C | C | I |
| EMC Testleri | A | C | C | C | C | C | C | I | I | **R** | I |
| Tedarik/BOM | A | C | C | C | C | I | I | I | C | I | **R** |

> **R** = Responsible (Yapan) | **A** = Accountable (Hesap Veren) | **C** = Consulted | **I** = Informed

---

## 🎯 Sonraki Adımlar (Birlikte İlerleyeceğimiz Fazlar)

1. **[ ] Faz 1-A:** Teknik Spesifikasyon Belgesi — Hedef parametreler (EIN, THD+N, frekans yanıtı, gecikme)
2. **[ ] Faz 1-B:** Mimari & Blok Diagram — Sinyal zinciri tasarımı
3. **[ ] Faz 1-C:** Bileşen Seçimi — ADC/DAC, USB controller, FPGA/DSP, preamp IC araştırması
4. **[ ] Faz 2:** PCB & Devre Tasarımı
5. **[ ] Faz 3:** Firmware & Yazılım
6. **[ ] Faz 4:** Test & Doğrulama
7. **[ ] Faz 5:** Üretim & Lansman
