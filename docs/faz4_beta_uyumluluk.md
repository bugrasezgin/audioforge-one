# 🛡️ AudioForge ONE — Faz 4: Beta & Uyumluluk Testleri
**Süre:** Ay 11–13 (3 Ay)  
**Sorumlu:** PM + Test Müh. + Yazılım Geliştirici + Tedarik Uzmanı  
**Girdi:** PCB Rev B + Firmware v0.5 + Faz 3 onayı  
**Çıktı:** CE/FCC sertifikası + Beta raporu + PCB Rev C (üretime hazır)

---

## BÖLÜM 1 — CE/FCC Resmi Sertifikasyon Süreci

### 1.1 Test Laboratuvarı Seçimi

| Lab | Lokasyon | Avantaj |
|-----|----------|---------|
| **SGS Group** | Şangay / Hamburg | Hem Çin'de hem AB'de ofis, hızlı süreç |
| **TÜV Rheinland** | Köln / Shenzhen | CE + FCC aynı anda, güvenilir marka |
| **Bureau Veritas** | Hong Kong / Paris | Çin üretimi için uygun fiyatlı |
| **CNAS akredite Çin lab** | Shenzhen | En uygun maliyet, CE ön-test için |

> **Önerilen:** SGS Shenzhen — Çin üretim modelimizle senkron, CE + FCC kombine paket ~$4,000–6,000 USD

---

### 1.2 CE Sertifikasyon Kapsamı

#### Test 1: EN 55032 Class B — Radiated Emisyon
```
Amaç: Cihazın yaydığı radyo frekansı gürültüsünün sınırlar içinde olduğunu kanıtla

Test Koşulları:
• Yarı-yansımasız oda (SAR) veya GTEM hücresi
• 30 MHz – 1 GHz tarama (Class B için)
• 1 GHz – 6 GHz (USB 3.0 varsa — biz USB 2.0, bu aralık opsiyonel)
• Cihaz çalışır modda: USB bağlı, kayıt aktif, phantom açık

Class B Sınırları (EN 55032):
┌────────────────┬────────────────────┐
│ Frekans        │ Limit (dBµV/m @ 3m)│
├────────────────┼────────────────────┤
│ 30–230 MHz     │ 40 dBµV/m          │
│ 230 MHz–1 GHz  │ 47 dBµV/m          │
└────────────────┴────────────────────┘
```

#### Test 2: EN 55032 — Conducted Emisyon
```
Amaç: USB gücü üzerinden ana hatta geri yayılan gürültüyü ölç

Not: Bus-powered cihaz olduğumuz için bu test USB host cihazı üzerinden yapılır
Limit: 0.15 MHz – 30 MHz, Class B sınırları
```

#### Test 3: EN 55035 — Bağışıklık (Immunity)
```
Alt testler:
┌──────────────────────────────────────────────┬─────────────────┐
│ Test                                          │ Seviye          │
├──────────────────────────────────────────────┼─────────────────┤
│ ESD (EN 61000-4-2)                           │ ±4kV contact    │
│ Radiated RF immunity (EN 61000-4-3)          │ 3 V/m           │
│ EFT/Burst (EN 61000-4-4)                     │ ±1kV            │
│ Surge (EN 61000-4-5)                         │ ±0.5kV          │
│ Conducted RF immunity (EN 61000-4-6)         │ 3 Vrms          │
└──────────────────────────────────────────────┴─────────────────┘
Değerlendirme: Ses kalitesinde kabul edilemez bozulma olmamalı
```

#### Test 4: EN 62368-1 — Elektrik Güvenliği (LVD)
```
Kontrol noktaları:
• Kullanıcı erişilebilir devre: ≤ 42.4V peak (güvenli)
• Konnektör yalıtımı: XLR metal body → chassis GND uygun
• Kablo germe testi: USB-C kablo çekme dayanımı
• Sıcaklık yükselişi: Maks. 40°C yüklüde ölçüm
• Kısa devre koruması: +48V PTC sigorta doğrulama
```

#### Test 5: RoHS 3 (2015/863/EU) — Malzeme Beyanı
```
Kısıtlı maddeler:
├── Kurşun (Pb): < 0.1%
├── Cıva (Hg): < 0.1%
├── Kadmiyum (Cd): < 0.01%
├── Heksavalan Krom (Cr VI): < 0.1%
├── PBB: < 0.1%
├── PBDE: < 0.1%
└── 4 yeni madde (DEHP, BBP, DBP, DIBP): < 0.1%

Aksiyon: Tedarik uzmanı tüm BOM bileşenleri için RoHS
beyanı toplayacak (Mouser/Digikey compliance docs)
```

---

### 1.3 FCC Part 15 Class B (ABD Pazarı)

```
FCC SDoC (Supplier's Declaration of Conformity):
• Resmi lab testi + FCC ID zorunlu DEĞİL (Class B peripherals)
• Ancak test raporu saklanmalı
• Label: FCC ID yerine "Contains FCC ID: ..." veya SDoC logosu

Test: ANSI C63.4 standardına göre
Lab: FCC accredited (A2LA veya NVLAP)
Maliyet: ~$2,000–3,000 (CE ile birlikte paket alınırsa indirim)
```

---

### 1.4 Sertifikasyon Zaman Çizelgesi

```
AY 11  ├─[Rev B prototipi laba gönder]──────────────────────────►
       │  [Pre-test (in-house near-field) geçti mi?]────────────►
AY 12  ├─────────────────[Lab testi: 4–6 hafta]─────────────────►
       │                 [İlk sonuçlar: geçti/başarısız]────────►
AY 13  ├──────────────────────────────[Varsa düzeltme + retest]─►
       │                               [Sertifika alındı!]──────►
       └─────────────────────────────────────── [DoC imzalandı]─►
```

**Maliyet Özeti:**
| Sertifika | Maliyet (tahmini) |
|-----------|------------------|
| CE (EN 55032 + 55035 + 62368-1) | ~$3,500–5,000 |
| FCC SDoC | ~$1,500–2,500 |
| RoHS beyanı (lab analizi) | ~$500–800 |
| **Toplam** | **~$5,500–8,300** |

---

## BÖLÜM 2 — Companion App v1.0

### 2.1 Özellik Listesi

| Özellik | Öncelik | Durum |
|---------|---------|-------|
| Gerçek zamanlı gain metering (4 kanal) | 🔴 Zorunlu | ⬜ |
| Routing matrix GUI | 🔴 Zorunlu | ⬜ |
| Direct monitor karışım kontrolü | 🔴 Zorunlu | ⬜ |
| Auto Gain tetikleme butonu | 🔴 Zorunlu | ⬜ |
| Clip Safe toggle | 🔴 Zorunlu | ⬜ |
| Örnekleme hızı seçimi | 🔴 Zorunlu | ⬜ |
| Firmware güncelleme (OTA) | 🟡 Önemli | ⬜ |
| Preset kaydetme/yükleme | 🟡 Önemli | ⬜ |
| Loopback kanal ayarı | 🟡 Önemli | ⬜ |
| Dark/Light tema | 🟢 Tercihli | ⬜ |
| Türkçe dil desteği | 🟢 Tercihli | ⬜ |

---

### 2.2 Teknik Mimari

```
┌─────────────────────────────────────────────────────────────┐
│                    Companion App (Electron.js)               │
│                    Win10+ / macOS 12+                        │
│  ┌──────────────────┐    ┌──────────────────────────────┐   │
│  │   UI Katmanı     │    │   HID/USB Kontrol Katmanı    │   │
│  │  (React + CSS)   │    │   (hidapi / libusb wrapper)  │   │
│  └────────┬─────────┘    └──────────────┬───────────────┘   │
│           │                             │                    │
│  ┌────────▼─────────────────────────────▼───────────────┐   │
│  │              Uygulama Mantığı (Node.js)               │   │
│  │  • Gain state yönetimi                                │   │
│  │  • Routing matrix state                               │   │
│  │  • USB HID mesaj paketi oluştur/ayrıştır             │   │
│  │  • Firmware update protokolü (DFU)                   │   │
│  └───────────────────────────────────────────────────────┘   │
└──────────────────────────────┬──────────────────────────────┘
                               │ USB HID Custom Reports
                               ▼
                        AudioForge ONE
                         (XMOS XU316)
```

**Haberleşme Protokolü:**
```
USB HID Custom Report (64 byte):
[0]: Report ID (0x01)
[1]: Command (GAIN_SET / ROUTE_SET / AUTO_GAIN_START / CLIP_SAFE_SET)
[2]: Channel (0x00–0x01)
[3-4]: Value (16-bit, gain 0–650 = 0.0–65.0 dB)
[5-63]: Rezerv / Genişleme
```

---

### 2.3 UI/UX Tasarım İlkeleri

```
Ana Ekran Yerleşimi:

┌────────────────────────────────────────────────────────┐
│  AudioForge ONE            ● Bağlı  [⚙] [?]           │
├────────────────────────────────────────────────────────┤
│                                                        │
│  CH1: MIC/LINE          CH2: HI-Z                     │
│  ┌──────────────┐       ┌──────────────┐              │
│  │ ████░░░░ -18│       │ ██░░░░░░ -32│              │
│  │ GAIN: 45 dB │       │ GAIN: 28 dB │              │
│  │ [48V] [AIR] │       │ [AIR]       │              │
│  │ [AUTO] [SAFE│       │ [AUTO] [SAFE│              │
│  └──────────────┘       └──────────────┘              │
│                                                        │
├────────────────────────────────────────────────────────┤
│  MONITOR    ────────────○────────    HP1   ──○──      │
│  DIRECT MON: [OFF] [MONO] [STEREO]  HP2   ──○──      │
├────────────────────────────────────────────────────────┤
│  [ROUTING]  [PRESETS]  [SETTINGS]  [UPDATE]           │
└────────────────────────────────────────────────────────┘
```

---

## BÖLÜM 3 — Beta Kullanıcı Test Programı (Türkiye)

### 3.1 Beta Kullanıcı Profili

| Segment | Adet | Profil |
|---------|------|--------|
| Ev stüdyosu müzisyenler | 8 | Singer-songwriter, gitar+vokal kayıt |
| Podcaster / içerik üreticiler | 5 | YouTube, Spotify podcast |
| Öğrenciler (müzik okulu) | 4 | Ankara/İstanbul müzik fakülteleri |
| Yarı-profesyonel stüdyo | 3 | Küçük kayıt stüdyosu, klienlerle çalışan |
| **Toplam** | **20** | |

---

### 3.2 Beta Test Protokolü (4 Hafta)

```
HAFTA 1 — Kurulum & İlk İzlenim
├── Ürünü aç, kur, bağla (kurulum süresi ölç)
├── Companion App yükle ve cihazı tanı
├── İlk ses kaydı yap
└── Anket 1: İlk izlenim, kurulum kolaylığı (1–10 puan)

HAFTA 2 — Yoğun Kullanım
├── Kendi projelerinde kullan (en az 5 saat)
├── Auto Gain özelliğini dene
├── Clip Safe'i gerçek kayıtta test et
├── Direct Monitor ile çal ve kaydet
└── Rakip ürünle karşılaştır (varsa)

HAFTA 3 — Stres & Kenar Durumlar
├── Uzun süreli kayıt (3+ saat)
├── Farklı mikrofonlarla test (dinamik, kondenser, ribbon)
├── Farklı DAW'larla test (Reaper, Ableton, GarageBand)
├── Hub üzerinden bağlı kullanım
└── Anket 2: Sorunlar, istekler, genel memnuniyet

HAFTA 4 — Son Değerlendirme
├── Companion App kullanılabilirlik testi
├── Ses kalitesi değerlendirmesi (kör test)
├── Son anket: NPS skoru + detaylı geri bildirim
└── Odak grubu görüşmesi (isteğe bağlı, online)
```

---

### 3.3 Beta Başarı Kriterleri

| Metrik | Hedef |
|--------|-------|
| NPS (Net Promoter Score) | ≥ 40 |
| Kurulum süresi (kutıdan sese) | ≤ 3 dakika |
| Kritik hata bildirimi | 0 (crash, veri kaybı) |
| Ses kalitesi memnuniyeti | ≥ 4.0 / 5.0 |
| "Tekrar satın alır mısın?" | ≥ %75 Evet |
| Companion App kullanılabilirlik | ≥ 3.5 / 5.0 |

---

## BÖLÜM 4 — 500 Saat Uzun Süreli Stabilite Testi

### 4.1 Test Planı

```
Paralel Çalışan 5 Ünite × 100 Saat = 500 Ünite-Saat

Birim 1: Win11 + 96kHz + 12 saat/gün kayıt
Birim 2: macOS + 44.1kHz + 12 saat/gün oynatma
Birim 3: 40°C oda sıcaklığı + maksimum yük
Birim 4: USB hub üzerinden, 24 saat kesintisiz
Birim 5: Phantom açık, sürekli kondenser mikrofon bağlı

İzlenen Parametreler:
├── USB dropout sayısı (hedef: 0)
├── Gain drift (hedef: ±0.5 dB)
├── PCB sıcak nokta sıcaklığı (hedef: < 65°C)
├── Firmware crash sayısı (hedef: 0)
└── EIN değişimi başlangıca göre (hedef: ±1 dBu)
```

---

## BÖLÜM 5 — PCB Rev C: Üretim İçin Tasarım (DFM)

### 5.1 DFM Optimizasyonları

**Amaç:** Rev B'den üretime geçiş için maliyeti düşür, montaj verimliliğini artır

| Değişiklik | Neden |
|------------|-------|
| Tüm THT (delikli) bileşenleri SMD'ye dönüştür | JLCPCB otomatik montaj daha ucuz |
| Küçük kapasitör paketleri 0402→0603 (kritik olmayanlar) | Montaj hata oranı düşer |
| Test noktası (test pad) ekle: tüm ana ölçüm noktalarına | Fabrika QC kolaylaşır |
| Bileşen yönlendirmesini standartlaştır (hepsi aynı yön) | AOI (optik kontrol) hızlanır |
| JLCPCB Basic Library bileşen kullanım oranını %80'e çıkar | Extended parça ücretleri azalır |
| PCB kenar boşluğu: 3mm (V-cut için) | Panel üretimde fire azalır |
| Fiducial marker: 3 adet köşede | SMT pick-and-place doğruluğu artar |

---

### 5.2 Rev C Üretim Spesifikasyonu

| Parametre | Değer |
|-----------|-------|
| PCB boyutu | 150mm × 100mm |
| Katman | 4-layer |
| Bakır kalınlığı | 2 oz (dış), 1 oz (iç) |
| Yüzey işlem | ENIG (altın kaplama — RoHS uyumlu) |
| Lehim maskesi | Yeşil (standart), Siyah (premium görünüm için) |
| Min iz genişliği | 0.1mm |
| Min delik | 0.3mm |
| Empedans kontrolü | Layer 1 USB diff. pair: 90Ω ±10% |
| UL işareti | Zorunlu (UL markası PCB üzerinde) |

---

## BÖLÜM 6 — Ambalaj & Ürün Kimliği

### 6.1 Ambalaj İçeriği

```
Kutu İçeriği:
├── AudioForge ONE ses kartı
├── USB-C – USB-C kablo (1m, 5A kapasiteli)
├── USB-C – USB-A adaptör
├── Hızlı başlangıç kılavuzu (TR/EN/DE)
├── Güvenlik bilgi belgesi
└── İndirme kodu: Companion App + yazılım paketi

Ambalaj:
├── Dış kutu: %90 geri dönüştürülmüş karton
├── İç tampon: Kalıplı karton (plastik köpük YOK — çevre politikası)
└── Baskı: Soyolu boyasız, FSC sertifikalı
```

### 6.2 Label & İşaret Gereksinimleri

```
Ürün etiketi (alt panel):
┌────────────────────────────────────────┐
│ AudioForge ONE                         │
│ USB Audio Interface                    │
│ Model: AF-ONE-V1                       │
│ S/N: XXXXXXXXXX                        │
│ Input: 5V ⎓ 900mA (USB-C)             │
│ Made in China                          │
│ [CE] [FCC] [RoHS] [♻ WEEE]           │
│ Distributed by: [Şirket Adı], Turkey  │
└────────────────────────────────────────┘
```

---

## BÖLÜM 7 — Satıcı Kurulum Süreci (Türkiye)

### 7.1 Distribütör Anlaşması

| Kanal | Hedef Satıcı | Şehir | Model |
|-------|-------------|-------|-------|
| Müzik mağazası | Dore Müzik, Ses-İ Müzik | İstanbul | Konsinye + satın al |
| Online | Hepsiburada, Trendyol | — | Satıcı mağazası |
| Direkt | audioforge.com.tr | — | D2C, %15 daha ucuz |
| Stüdyo ekipman | Sesçi Baba, Nota Müzik | İstanbul/Ankara | Sergi + demo ünite |

### 7.2 Demo Ünite Planı

```
Her yetkili satıcıya:
├── 2 adet demo ünite (ücretsiz)
├── 1 adet display stand (lazer kesim akrilik)
├── Demo kılavuzu (Türkçe)
└── QR kod → YouTube tanıtım videosu
```

---

## BÖLÜM 8 — Faz 4 Go/No-Go Karar Tablosu

| Kriter | Hedef | Ağırlık |
|--------|-------|---------|
| CE sertifikası alındı | ✅ | 🔴 Zorunlu |
| FCC SDoC tamamlandı | ✅ | 🔴 Zorunlu |
| Beta NPS ≥ 40 | ✅ | 🔴 Zorunlu |
| Kritik hata = 0 | ✅ | 🔴 Zorunlu |
| 500 saat stabilite geçti | ✅ | 🔴 Zorunlu |
| Companion App v1.0 hazır | ✅ | 🔴 Zorunlu |
| PCB Rev C DFM onaylandı | ✅ | 🟡 Önemli |
| Distribütör anlaşması imzalandı | ≥ 2 satıcı | 🟡 Önemli |
| Ambalaj onaylandı | ✅ | 🟡 Önemli |

```
FAZ 5'E GEÇİŞ:
Tüm 🔴 + en az 2/3 🟡 → SERİ ÜRETİME GEÇ ✅
```

---

## BÖLÜM 9 — Faz 4 Maliyet Özeti

| Kalem | Maliyet |
|-------|---------|
| CE + FCC sertifikasyon | ~$6,000 |
| Beta birim üretimi (25 adet) | ~$3,500 |
| Companion App geliştirme (3 ay) | Ekip maliyeti dahil |
| Ambalaj tasarım & kalıp | ~$1,200 |
| Demo üniteleri (10 adet) | ~$1,400 |
| **Toplam Faz 4 harcama** | **~$12,100** |
