# 📋 AudioForge ONE — Tam Test Prosedürü
**Versiyon:** 1.0 | **Tarih:** 2026-04-28  
**Hazırlayan:** Test & Doğrulama Mühendisi  
**Geçerlilik:** Faz 3 Alpha + Faz 4 Beta + Fabrika QC

---

## TEST KATEGORİLERİ

| # | Kategori | Ne Zaman | Süre |
|---|----------|----------|------|
| T1 | Fabrika Çıkış QC | Her birim, seri üretimde | 15 dk |
| T2 | Elektriksel Ölçümler | Faz 3 Alpha (Rev A & B) | 4–6 saat |
| T3 | USB & Yazılım | Faz 3 Alpha + Her release | 2–3 saat |
| T4 | Fonksiyon Testleri | Faz 3 + Beta birimler | 1 saat |
| T5 | CE/FCC Lab Hazırlık | Faz 4 öncesi | 1 gün |

---

## T1 — FABRİKA ÇIKIŞ QC (Her Birim)

**Amaç:** Seri üretimde her birimin temel işlevselliğini doğrula  
**Ekipman:** Multimetre, bilgisayar, kulaklık, test kablosu  
**Süre:** ~15 dakika/birim

### T1.1 — Güç & Voltaj Kontrolü

```
Adım 1: USB-C bağla (bilgisayar veya 5V/2A adaptör)
Adım 2: Multimetre ile ölç:
         └── TP1 (DVDD): 3.30V ± 0.05V       → GEÇ / KAL
         └── TP2 (AVDD+): +12.0V ± 0.3V      → GEÇ / KAL
         └── TP3 (AVDD-): −12.0V ± 0.3V      → GEÇ / KAL
         └── TP4 (+48V, 48V butonu basılı): 48.0V ± 2.0V → GEÇ / KAL
Adım 3: Akım ölçümü (USB): ≤ 500mA (boşta)  → GEÇ / KAL

KAL kriteri: Herhangi bir voltaj sınır dışındaysa → HATA KODU: V-ERR
```

### T1.2 — USB Enumeration

```
Adım 1: Windows 10 bilgisayara USB-C ile bağla
Adım 2: Aygıt Yöneticisi'ni aç
Adım 3: "Ses, video ve oyun denetleyicileri" altında
         "AudioForge ONE" görünmeli              → GEÇ / KAL
Adım 4: Özellikler → Sürücü: "USB Audio Device" → GEÇ / KAL
Süre: ≤ 10 saniye (enumeration)

KAL: Cihaz görünmüyorsa → HATA KODU: USB-ERR
```

### T1.3 — Ses Geçiş Testi (Hızlı)

```
Ekipman: Test sinyal kablosu (3.5mm TRS → XLR)
          Kulaklık

Adım 1: 1kHz test tonu üret (telefon uygulaması yeterli)
Adım 2: XLR Ch1 girişine bağla, Gain: 40dB
Adım 3: HP1 çıkışına kulaklık tak
Adım 4: Ton duyulmalı, temiz, gürültüsüz        → GEÇ / KAL
Adım 5: Hi-Z Ch2 girişine geç, tekrar          → GEÇ / KAL
Adım 6: Monitor Out L/R: ton çıkışı var        → GEÇ / KAL

KAL: Ses yoksa veya yüksek gürültü varsa → HATA KODU: AUD-ERR
```

### T1.4 — LED & Kontrol Doğrulama

```
Adım 1: 48V butona bas → LED yanmalı            → GEÇ / KAL
Adım 2: AIR butona bas → LED yanmalı            → GEÇ / KAL  
Adım 3: Gain knob çevir → Meter LED'leri tepki vermeli → GEÇ / KAL
Adım 4: HP1 volume knob → Ses değişmeli         → GEÇ / KAL
Adım 5: HP2 volume knob → Ses değişmeli         → GEÇ / KAL

KAL: Tepki vermeyen kontrol varsa → HATA KODU: CTL-ERR
```

### T1.5 — QC Sonuç Kaydı

```
Birim Seri No: __________   Tarih: __________
Operatör: __________        Shift: __________

T1.1 Voltaj:   GEÇ / KAL   Hata: _______
T1.2 USB:      GEÇ / KAL   Hata: _______
T1.3 Ses:      GEÇ / KAL   Hata: _______
T1.4 Kontrol:  GEÇ / KAL   Hata: _______

SONUÇ: ■ ONAYLANDI  □ REDDEDİLDİ
```

**Hedef hata oranı:** ≤ %2 (20 birimde 1'den az)

---

## T2 — ELEKTRİKSEL ÖLÇÜM PROSEDÜRLERİ

**Ekipman:** Audio Precision APx515 (veya QA403)  
**Ortam:** Sessiz oda, 23°C ± 2°C, %50 ± 10 nem  
**Örnekleme:** Her test için 5 prototip, en kötü değeri raporla

---

### T2.1 — EIN Ölçümü (Adım Adım)

```
Hazırlık:
□ APx515'i 30 dakika ısınmaya bırak
□ XLR girişine 50Ω terminatör tak (1% metal film direnç)
□ Tüm ekran ve RF kaynakları alandan uzaklaştır

Prosedür:
1. APx515 → Generator: KAPALI (sinyal üretme)
2. APx515 → Analyzer: "Noise Floor" modu
3. AudioForge ONE → Gain: maksimum (65 dB)
4. AudioForge ONE → 48V: KAPALI
5. USB kayıt aktif (96kHz, 24-bit)
6. APx515: A-weighted filtre AÇ
7. 30 saniye ölçüm al
8. EIN = Ölçülen_gürültü_dBu − Kazanç_dB

Kayıt:
Prototip #1: EIN = _____ dBu
Prototip #2: EIN = _____ dBu
Prototip #3: EIN = _____ dBu
En kötü değer: _____ dBu

Kabul: ≤ −131 dBu ✅  |  −129 dBu ⚠️  |  > −127 dBu ❌

Başarısız aksiyon:
→ Preamp besleme LDO'sunu kontrol et (LP5907 ile değiştir)
→ PCB ground plane via dansitesini artır
→ AVDD decoupling kapasitörlerini gözden geçir
```

---

### T2.2 — THD+N Ölçümü (Adım Adım)

```
Prosedür:
1. APx515 Generator → 1kHz, −1dBFS (analog çıkış)
2. XLR girişine bağla (dengeli, 600Ω kaynak empedansı)
3. Gain: minimum (hat girişi seviyesi)
4. USB kayıt aktif (96kHz, 24-bit)
5. APx515 Analyzer → "THD+N" modu
6. Frekans sweep: 20Hz – 20kHz (log, 1/3 oktav)
7. Her noktada 3 ölçüm al, ortalamasını kaydet

Sonuç tablosu (doldur):
┌─────────┬──────────┬──────────────┐
│ Hz      │ Hedef    │ Ölçülen      │
├─────────┼──────────┼──────────────┤
│ 20      │ ≤0.003%  │ _________    │
│ 100     │ ≤0.002%  │ _________    │
│ 1k      │ ≤0.0015% │ _________    │
│ 10k     │ ≤0.002%  │ _________    │
│ 20k     │ ≤0.003%  │ _________    │
└─────────┴──────────┴──────────────┘

Başarısız aksiyon:
→ Düşük frekansta yüksek THD: Giriş kapasitörlerini kontrol et
→ Yüksek frekansta yüksek THD: THAT1512 besleme stabilitesini ölç
→ Tüm frekanslarda yüksek: Ground loop var mı kontrol et
```

---

### T2.3 — Frekans Yanıtı (Adım Adım)

```
Prosedür:
1. APx515 → "Frequency Response" modu
2. Chirp sweep: 10Hz – 22kHz, −20dBFS
3. Gain: 40dB (sabit)
4. Örnekleme: 96kHz
5. Grafik: dBr (ref: 1kHz) vs. frekans

Kabul bandı:
├── 20Hz–20kHz: ±0.1dB         → ✅ Mükemmel
├── 20Hz–20kHz: ±0.5dB         → ⚠️ Revizyon öner
└── 20Hz–20kHz: >±1.0dB        → ❌ Revizyon zorunlu

Özel kontrol noktaları:
□ 20Hz'de sarkma var mı? (→ giriş kapasitörü küçük)
□ 15kHz üzerinde düşüş? (→ THAT1512 bantgenişliği sorunu)
□ Herhangi bir rezonans/tepe? (→ ground loop veya EMI)
```

---

### T2.4 — CMRR Ölçümü (Adım Adım)

```
Test kablosu hazırla:
Y-adaptör: Sinyal kaynağı → hem XLR Pin2 hem Pin3 (aynı faz)

Prosedür:
1. APx515 → 1kHz, −10dBFS
2. Y-adaptörle hem Pin2 hem Pin3'e AYNI sinyali gönder
3. Preamp çıkışını ölç (ortak mod sinyali)
4. Diferansiyel kazancı ayrıca ölç (normal XLR bağlantısıyla)
5. CMRR = 20×log10(Diferansiyel_Kazanç / Ortak_Mod_Kazancı)

Hedef: ≥ 80dB @ 1kHz

Başarısız aksiyon:
→ 6.81kΩ phantom resistorları ölç: eşleşme ≤ ±0.5Ω olmalı
→ Gerekirse ±0.05% toleranslı dirençlerle değiştir
→ PCB layout: Pin2/Pin3 yollarının simetrik uzunlukta olduğunu doğrula
```

---

### T2.5 — Phantom Thump Testi (Adım Adım)

```
Ekipman: Kondenser mikrofon, kulaklık, APx515 veya DAW

Prosedür:
1. Mikrofon bağlı, Gain: 40dB, kayıt aktif
2. 48V butonuna bas → dalga formunu kaydet
3. 5 saniye bekle
4. 48V butonunu kapat → dalga formunu kaydet
5. Pik değeri ölç (dBFS cinsinden)

Açma geçici: ≤ −70dBFS  ✅ | ≤ −60dBFS ⚠️ | > −60dBFS ❌
Kapama geçici: ≤ −70dBFS ✅ | ≤ −60dBFS ⚠️ | > −60dBFS ❌

Başarısız aksiyon:
→ Soft-start kondansatörünü artır: 100µF → 220µF
→ RC direncini artır: 10kΩ → 22kΩ
→ MOSFET gate sürüş hızını azalt
```

---

## T3 — USB & YAZILIM TESTLERİ

### T3.1 — Latency Ölçümü (Adım Adım)

```
Ekipman: Windows 10 PC, Reaper DAW, 3.5mm loopback kablosu

Kurulum:
1. AudioForge ONE → Ch1 OUT → Ch1 IN (loopback kablo)
2. Reaper → ASIO modu → AudioForge ONE sürücüsü
3. Örnekleme: 96kHz, Buffer: 64 sample
4. Yeni proje → Track 1: MIDI klik üret (120 BPM)
5. Track 2: Ch1 girişini kaydet

Ölçüm:
6. 4 bar kaydet
7. MIDI klik ile kaydedilen dalga arasındaki fark = gecikme
8. Formül: t(ms) = örnek_farkı / 96000 × 1000

Hedef tablosu:
┌───────────┬────────────┬──────────┬──────────┐
│ SR        │ Buffer     │ Hedef    │ Ölçülen  │
├───────────┼────────────┼──────────┼──────────┤
│ 44.1kHz   │ 256 sample │ ≤12ms    │ ____ms   │
│ 48kHz     │ 128 sample │ ≤8ms     │ ____ms   │
│ 96kHz     │ 64 sample  │ ≤4ms     │ ____ms   │
│ 192kHz    │ 64 sample  │ ≤3ms     │ ____ms   │
└───────────┴────────────┴──────────┴──────────┘
```

---

### T3.2 — 24 Saat Stabilite Testi (Adım Adım)

```
Hazırlık:
1. 3 birim paralel kur (farklı bilgisayarlar)
2. Birim A: Win11, 96kHz, kayıt modu
3. Birim B: macOS 14, 48kHz, oynatma modu
4. Birim C: Ubuntu 22.04, 44.1kHz, kayıt+oynatma

Otomasyon (Reaper Script / bash):
- Her 10 saniyede bir 1kHz sinyal üret + kaydet
- Dropout tespiti: RMS'de ani düşüş > 20dB = dropout
- Log dosyasına yaz: timestamp, dropout_count, RMS_level

24 saat sonunda kontrol et:
□ Birim A dropout: ____  (Hedef: 0)
□ Birim B dropout: ____  (Hedef: 0)
□ Birim C dropout: ____  (Hedef: 0)
□ USB bağlantısı hiç kesildi mi: EVET / HAYIR
□ Firmware crash: EVET / HAYIR

Başarısız aksiyon:
→ USB common-mode choke değerini artır
→ XMOS firmware USB isochronous buffer boyutunu gözden geçir
```

---

### T3.3 — Platform Uyumluluk (Adım Adım)

```
Her platform için aynı prosedür:

1. AudioForge ONE'ı bağla (sürücüsüz)
2. Sistem ses ayarlarında cihaz görünüyor mu? ____
3. DAW'da giriş olarak seçilebiliyor mu? ____
4. 1kHz test tonu kaydedildi mi? ____
5. Oynatma (monitoring) çalışıyor mu? ____
6. Örnekleme hızı değişimi: 44.1→96→192 sorunsuz mu? ____
7. Uyku modundan dönüşte yeniden bağlantı kuruldu mu? ____

Platform matrisi:
         Win10  Win11  macOS12 macOS14  Ubuntu  iOS
Enum.:   [ ]    [ ]    [ ]     [ ]      [ ]     [ ]
Kayıt:   [ ]    [ ]    [ ]     [ ]      [ ]     [ ]
Oynat.:  [ ]    [ ]    [ ]     [ ]      [ ]     [ ]
192kHz:  [ ]    [ ]    [ ]     [ ]      [ ]     N/A
Uyku:    [ ]    [ ]    [ ]     [ ]      [ ]     [ ]
```

---

## T4 — FONKSİYON TESTLERİ

### T4.1 — Auto Gain Test Prosedürü

```
Senaryo A — Normal Mikrofon Kaydı:
1. Kondenser mikrofon bağla (48V aç)
2. Gain knob: 40dB
3. AUTO GAIN butonuna 3 saniye bas (başlat)
4. LED halkası: Turuncu (tarama modunda) → görülmeli ✅
5. Mikrofonun önünde normal ses ile konuş
6. 10 saniye içinde LED: Yeşil animasyon → "Kilitlendi" ✅
7. DAW'da seviye: −18dBFS ± 3dB → ✅
8. Gain knob'u çevir: Auto Gain iptal, LED beyaz → ✅

Senaryo B — Sessiz Ortam (Mic uzakta):
1. Mikrofon bağlı, oda sessiz
2. AUTO GAIN başlat
3. Gain maksimuma çıkar (65dB) → LED kırmızı flash ✅
4. Konuşmaya başla → Gain düşer → Kilitlendi ✅

Senaryo C — Çok Yüksek Kaynak:
1. Sinyal jeneratör: −6dBFS
2. AUTO GAIN başlat
3. Gain minimum konuma gider → −18dBFS'e getirir ✅
4. Kilitlenme: ≤ 10 saniye ✅

SONUÇ: 3/3 senaryo geçti mi? EVET / HAYIR
```

---

### T4.2 — Clip Safe Test Prosedürü

```
Ekipman: Sinyal jeneratör, DAW (kayıt aktif), osiloskop (opsiyonel)

Prosedür:
1. Gain: 55dB, kayıt başlat (96kHz, 24-bit)
2. Jeneratör: Ani +6dBFS spike gönder (50ms burst)
3. Osiloskop: Clip LED tepki süresi ölç
4. DAW kaydını incele:

   Beklenen dalga formu:
   Normal ──────┐ Spike ┌──── Toparlanma ────
   Seviye  ─────┘clip   └─── (−2dB düşürüldü)

   Kontrol noktaları:
   □ Spike anında clipping (kırpma) VAR MI?    → HAYIR olmalı ✅
   □ Gain düşüş tepki süresi: ≤ 5ms            → ✅
   □ Spike sonrası 5 saniyede eski kazanca dönüş → ✅
   □ LED: Clip uyarısı yaktı mı?               → ✅

Stres testi:
5. Aynı spike'ı 10 kez arka arkaya gönder
6. Her seferinde kazanç düşüşü çalıştı mı?    → ✅
7. Firmware crash yok mu?                      → ✅
```

---

### T4.3 — Direct Monitor Test Prosedürü

```
Ekipman: Mikrofon, kulaklık, kronometre, DAW

Gecikme Testi:
1. HP1'e kulaklık tak
2. Direct Monitor: MONO konuma al
3. Mikrofonun önüne "1-2-3" say → Kulaklıkta duyulsun
4. Gecikme: Algılanamaz (< 5ms hedef, insan eşiği ~10ms)
   → Subjektif değerlendirme: Gecikme hissediliyor mu? EVET/HAYIR

Karışım Testi:
5. DAW'da 1kHz sinyal oynat (USB üzerinden)
6. Mikrofona konuş
7. MONO modda: Hem mikrofon hem DAW tonu duyulmalı ✅
8. Sadece DAW modu (Direct Mon: OFF): Sadece DAW ✅
9. HP2'de bağımsız volume çalışıyor mu? ✅
```

---

## T5 — CE/FCC LAB HAZIRLIK KONTROL LİSTESİ

### Lab'a Göndermeden Önce

```
Doküman Hazırlığı:
□ Teknik dosya (Technical File) hazır
□ Blok diagram (sinyal zinciri)
□ Devre şeması (NDA altında lab'a teslim)
□ BOM listesi (malzeme bildirimi)
□ RoHS uyum beyanları (tüm bileşenler için)
□ Kullanım kılavuzu taslağı

Fiziksel Hazırlık:
□ 3 adet Rev B prototipi (özdeş, üretime yakın)
□ USB-C kablo (ürünle birlikte verilecek)
□ Kullanıcı kılavuzu (en azından taslak)
□ CE işareti mockup (etikette)

Near-Field Pre-Test (In-House — Lab öncesi):
□ 30–300MHz: Limit altında (EN 55032 B sınırı referans)
□ USB bölgesi (480MHz harmonikleri): Kontrol edildi
□ +48V switcher bölgesi: Kontrol edildi
□ Sorunlu alan varsa: Ferrit bead / shield eklendi

Test Modları (Lab'da çalıştırılacak):
□ Mod 1: USB bağlı, boşta, kayıt yok
□ Mod 2: USB bağlı, 96kHz kayıt aktif
□ Mod 3: USB bağlı, +48V phantom açık, kayıt aktif
□ Mod 4: USB bağlı, max gain, sinyal var
```

---

## TEST SONUÇ ÖZETİ ŞABLONU

```
Test Tarihi: ____________   Rev: ___   Firmware: ___

T1 — Fabrika QC:
  Voltajlar:        GEÇ / KAL   Not: ____________
  USB Enumeration:  GEÇ / KAL   Not: ____________
  Ses Geçişi:       GEÇ / KAL   Not: ____________
  Kontroller:       GEÇ / KAL   Not: ____________

T2 — Elektriksel:
  EIN:              ___ dBu      Hedef: ≤−131     GEÇ/KAL
  THD+N @ 1kHz:     ____ %       Hedef: ≤0.0015%  GEÇ/KAL
  Frekans Yanıtı:   ±___ dB      Hedef: ±0.1dB    GEÇ/KAL
  CMRR:             ___ dB       Hedef: ≥80dB     GEÇ/KAL
  Phantom Thump:    ___ dBFS     Hedef: <−70dBFS  GEÇ/KAL

T3 — USB & Yazılım:
  Latency @96kHz:   ___ ms       Hedef: ≤4ms      GEÇ/KAL
  24h Stabilite:    ___ dropout  Hedef: 0         GEÇ/KAL
  Platform (6/6):   ___          Hedef: 6/6       GEÇ/KAL

T4 — Fonksiyon:
  Auto Gain:        GEÇ / KAL   Not: ____________
  Clip Safe:        GEÇ / KAL   Not: ____________
  Direct Monitor:   GEÇ / KAL   Not: ____________

GENEL SONUÇ: ■ ONAYLANDI  □ REVİZYON GEREKLİ  □ REDDEDİLDİ

İmza (Test Müh.): ________________   Tarih: ____________
İmza (PM):        ________________   Tarih: ____________
```
