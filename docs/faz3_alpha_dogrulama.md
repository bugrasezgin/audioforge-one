# 🧪 AudioForge ONE — Faz 3: Alpha Doğrulama
**Süre:** Ay 8–10 (3 Ay)  
**Sorumlu:** Test & Doğrulama Mühendisi + Analog Devre Müh. + Firmware Müh.  
**Girdi:** PCB Rev A + Firmware v0.1 çalışan prototip  
**Çıktı:** PCB Rev B düzeltme listesi + Spesifikasyon uyumluluk raporu

---

## BÖLÜM 1 — Elektriksel Ölçüm Protokolleri

### 1.1 Test Ekipmanları

| Ekipman | Model | Kullanım |
|---------|-------|---------|
| Ses Analizörü | **APx515** (Audio Precision) veya **QuantAsylum QA403** (bütçe dostu) | EIN, THD+N, DNR, frekans yanıtı |
| Osiloskop | Rigol DS1054Z veya Siglent SDS1204X | Sinyal bütünlüğü, phantom geçici dalga |
| Multimetre | Fluke 87V | DC voltaj ölçümleri |
| Kalibrasyon kaynağı | Genelec 1032C veya benzer | Referans |
| USB Analizörü | Ellisys USB Explorer 360 | USB paket analizi |
| Empedans ölçer | Keysight E4990A | Giriş/çıkış empedans doğrulama |
| EMC pretest alıcısı | Rigol DSA815-TG + Near-field probe seti | Pre-compliance tarama |

> 💡 **Bütçe Notu:** QA403, APx515'in yaklaşık 1/10 fiyatına benzer kalitede ölçüm yapabiliyor. Alpha aşaması için yeterli.

---

### 1.2 Test 1: EIN (Eşdeğer Giriş Gürültüsü)

**Hedef:** ≤ −131 dBu  
**Yöntem:** IEC 60268-1 standardına göre

```
Test Kurulumu:
┌─────────────┐
│  50Ω kaynak │──► XLR Giriş ──► AudioForge ONE ──► APx515 Giriş
│  (terminatör)│    Gain: 60 dB      (USB kayıt modu)
└─────────────┘

Adımlar:
1. Giriş XLR'a 50Ω terminatör tak (kısa devre değil — mikrofon sim.)
2. Kazancı maksimuma al (60 dB)
3. Phantom power KAPALI
4. APx515'te "Noise Floor" ölçümü başlat
5. A-weighted filtre uygula
6. 10 ölçüm al, ortalamasını hesapla
7. EIN = Ölçülen gürültü − Kazanç (dB cinsinden)

Kabul kriteri:   EIN ≤ −131 dBu  ✅
Sınır kriteri:   EIN ≤ −129 dBu  ⚠️ (Scarlett ile aynı seviye)
Red kriteri:     EIN > −127 dBu  ❌ (revizyona git)
```

---

### 1.3 Test 2: THD+N (Toplam Harmonik Bozulma + Gürültü)

**Hedef:** ≤ 0.0015% @ 1kHz, −1 dBFS  
**Yöntem:** IEC 60268-3

```
Test Kurulumu:
APx515 Çıkış ──► XLR Giriş ──► AudioForge ONE ──► USB ──► APx515 Giriş
(1kHz, −1 dBFS)    Gain: 0 dB    (passthrough kaydı)

Adımlar:
1. 1 kHz sinyal üret, −1 dBFS seviyesinde (APx515 çıkış)
2. Kazanç: minimum (0 dB hat girişi sim.)
3. APx515 THD+N sweep başlat (20Hz–20kHz)
4. Her 1/3 oktav bandında ölç
5. En kötü değeri raporla

Frekans sweep sonuçları tablosu:
┌──────────┬────────────┬────────────┐
│ Frekans  │ Hedef      │ Ölçülen    │
├──────────┼────────────┼────────────┤
│ 20 Hz    │ ≤ 0.003%   │ ___.___ %  │
│ 100 Hz   │ ≤ 0.002%   │ ___.___ %  │
│ 1 kHz    │ ≤ 0.0015%  │ ___.___ %  │
│ 10 kHz   │ ≤ 0.002%   │ ___.___ %  │
│ 20 kHz   │ ≤ 0.003%   │ ___.___ %  │
└──────────┴────────────┴────────────┘
```

---

### 1.4 Test 3: Frekans Yanıtı

**Hedef:** 20 Hz – 20 kHz, ±0.1 dB  
**Yöntem:** APx515 chirp sweep

```
Test Kurulumu:
APx515 ──► Giriş ──► AudioForge ONE ──► USB ──► APx515

Adımlar:
1. APx515: 20 Hz – 20 kHz log-sweep, −20 dBFS
2. Kazanç: sabit (40 dB)
3. Örnekleme: 96 kHz (geçiş bandı tam görünsün)
4. Grafik: dB vs. Frekans (yarı-log ölçek)

Kabul:
├── ±0.1 dB @ 20Hz–20kHz   → ✅ Mükemmel
├── ±0.5 dB @ 20Hz–20kHz   → ⚠️ Kabul edilebilir
└── >±1.0 dB herhangi noktada → ❌ Revizyon gerekli
```

---

### 1.5 Test 4: Dinamik Aralık (ADC + DAC)

**Hedef:** ADC ≥ 120 dB / DAC ≥ 112 dB (A-weighted)

```
ADC Dinamik Aralık Testi:
1. −60 dBFS, 1 kHz sinyal gir
2. APx515: A-weighted noise floor ölç
3. DR = 60 dB + SNR(ölçülen)

DAC Dinamik Aralık Testi:
1. DAC'a −60 dBFS dijital sinyal gönder (USB üzerinden)
2. Analog çıkışı APx515'e bağla
3. APx515: A-weighted noise floor ölç
```

---

### 1.6 Test 5: CMRR (Common-Mode Rejection Ratio)

**Hedef:** ≥ 80 dB @ 1 kHz

```
Test Kurulumu:
Aynı faz 1kHz sinyal ──► XLR Pin 2 ─┐
                                      ├──► AudioForge ONE ──► APx515
Aynı faz 1kHz sinyal ──► XLR Pin 3 ─┘

CMRR = 20 × log10(Diferansiyel kazanç / Common-mode kazanç)

Kritik kontrol: 6.81kΩ phantom resistorları eşleşme toleransı
Eğer CMRR < 60 dB → Dirençleri ±0.01% ile değiştir
```

---

### 1.7 Test 6: Phantom Power Geçici Dalga (Thump Testi)

**Hedef:** Phantom açma/kapama sesinin kulaklık çıkışında < −70 dBFS olması

```
Adımlar:
1. Mikrofonu bağla, kulaklığı tak, kayıt başlat
2. 48V anahtarını aç → Dalga formunu kaydet
3. 48V anahtarını kapat → Dalga formunu kaydet
4. Pik seviyesini ölç

Soft-start devresi çalışıyorsa:
├── Açma geçici: < −70 dBFS    → ✅
└── Kapama geçici: < −70 dBFS  → ✅

Başarısız olursa: RC sabiti artır (100µF → 220µF)
```

---

## BÖLÜM 2 — USB Gecikme & Stabilite Testleri

### 2.1 Round-Trip Latency Ölçümü

**Hedef:** ≤ 4 ms @ 96 kHz / 64 sample buffer

```
Test Yöntemi (Loopback Metodu):
┌──────────────────────────────────────────────────────────┐
│ PC                                                       │
│  DAW (Reaper/ASIO) ──► USB OUT ──► AudioForge ONE       │
│                                          │               │
│                            Analog loopback (kablo)       │
│                                          │               │
│  DAW Kayıt ◄────────── USB IN ◄──────────┘               │
│                                                          │
│  Gecikme = Kayıt edilen sinyalin başlangıç gecikmesi     │
└──────────────────────────────────────────────────────────┘

Adımlar:
1. Reaper'da 96 kHz, ASIO modu, 64 sample buffer
2. Kanal 1 çıkış → Kanal 1 giriş (kablo ile)
3. Referans "klik" sesi üret
4. Kaydedilen sinyalin zamansal farkını ölç
5. ms cinsine çevir: t = samples / sample_rate × 1000

Hedef buffer boyutları:
┌──────────────┬─────────────┬──────────┬──────────┐
│ Örnekleme Hz │ Buffer      │ Hedef ms │ Ölçülen  │
├──────────────┼─────────────┼──────────┼──────────┤
│ 44.1 kHz     │ 256 sample  │ ≤ 12 ms  │ ___ ms   │
│ 48 kHz       │ 128 sample  │ ≤ 8 ms   │ ___ ms   │
│ 96 kHz       │ 64 sample   │ ≤ 4 ms   │ ___ ms   │
│ 192 kHz      │ 64 sample   │ ≤ 3 ms   │ ___ ms   │
└──────────────┴─────────────┴──────────┴──────────┘
```

---

### 2.2 USB Stabilite Stres Testi

**Süre:** 24 saat kesintisiz kayıt & oynatma

```
Test Senaryoları:
┌─────┬────────────────────────────────────────────────────┐
│ S1  │ 24 saat @ 96kHz, 64 sample: dropout sayısı = 0    │
│ S2  │ USB hub üzerinden bağlı: dropout sayısı = 0       │
│ S3  │ USB uzatma kablosu (5m): dropout sayısı ≤ 2/saat  │
│ S4  │ Windows uyku modundan dönüş: enumerate = ✅       │
│ S5  │ macOS uyku modundan dönüş: enumerate = ✅         │
│ S6  │ Örnekleme hızı değişimi (44.1→96→192): sorunsuz  │
│ S7  │ Sıcaklık: 40°C ortamda 4 saat: dropout = 0       │
└─────┴────────────────────────────────────────────────────┘

Dropout Tespiti: REW (Room EQ Wizard) veya Reaper glitch detect plugin
```

---

### 2.3 Platform Uyumluluk Matrisi

| Test | Windows 10 | Windows 11 | macOS 12 | macOS 14 | Ubuntu 22.04 | iOS 16 |
|------|-----------|-----------|---------|---------|------------|-------|
| USB Enumerate | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Kayıt (stereo) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Oynatma | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| 192 kHz | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ❌ |
| Loopback | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Auto Gain | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |

> ⬜ = Test edilecek &emsp; ✅ = Geçti &emsp; ❌ = Hedef değil / başarısız

---

## BÖLÜM 3 — Fonksiyon Testleri

### 3.1 Auto Gain Doğrulama

```
Senaryo 1 — Sessiz Mikrofon:
1. Mikrofon bağla (hiç konuşma yok)
2. Auto Gain butona bas
3. Beklenen: Gain maksimuma çıkar (65 dB), LED kırmızı → turuncu
4. Konuşmaya başla (-18 dBFS hedef)
5. Beklenen: Gain kilitlendi, LED yeşil animasyon

Senaryo 2 — Yüksek Sesli Kaynak:
1. Sinyal jeneratörü ile −6 dBFS seviyesinde sinyal ver
2. Auto Gain butona bas
3. Beklenen: Gain düşer (10–20 dB), −18 dBFS'e getirir
4. Kilitlenme süresi: ≤ 10 saniye

Senaryo 3 — Knob Override:
1. Auto Gain çalışırken gain knob'u çevir
2. Beklenen: Auto Gain iptal, manuel mod aktif (LED rengi değişir)
```

---

### 3.2 Clip Safe Doğrulama

```
Test Kurulumu:
Sinyal Jeneratör ──► XLR Giriş (−0.5 dBFS, ani)

Adımlar:
1. Kazanç 50 dB'de sabitle
2. Jeneratör ile ani +10 dBFS spike gönder
3. Ölçüm: Clip anından gain düşüşüne kadar gecikme
   Hedef: ≤ 5 ms
4. Kaydedilen dalga formunda kırpma (clip) olmamalı
5. Spike sonrası: Kazanç eski değerine dönmeli (5 saniye sonra)
```

---

### 3.3 Direct Monitor Analog Bypass Testi

```
Adımlar:
1. Mic bağla → HP1'e kulaklık tak
2. Direct Monitor switch: MONO konumuna al
3. Konuş → Kulaklıkta kendi sesin duyulmalı
4. Gecikme: Algılanamaz (< 1ms — insan algısı sınırı ~10ms)
5. DAW'da kayıt yaparken Direct Monitor: Her ikisi çalışmalı
6. Kayıt durdurulduğunda: Direct Monitor hâlâ çalışmalı
```

---

## BÖLÜM 4 — EMC Pre-Compliance Kontrol Listesi

### 4.1 CE Gereklilik Haritası (Avrupa)

| Direktif | Standart | Test | Durum |
|---------|---------|------|-------|
| EMC Direktifi 2014/30/EU | EN 55032 Class B | Emisyon (radiated + conducted) | ⬜ |
| EMC Direktifi | EN 55035 | Bağışıklık (immunity) | ⬜ |
| LVD Direktifi 2014/35/EU | EN 62368-1 | Elektrik güvenliği | ⬜ |
| RoHS 3 (2015/863/EU) | — | Malzeme beyanı | ⬜ |
| USB-IF | TID compliance | USB-C | ⬜ |

---

### 4.2 Pre-Compliance Near-Field Tarama (In-House)

**Ekipman:** Rigol DSA815-TG + Near-field probe seti (H-field + E-field)

```
Tarama Prosedürü:
1. DSA815'i 30 MHz – 1 GHz tarama moduna al
2. Near-field H-probe ile PCB'yi 1cm mesafeden tara
3. Yüksek emisyon noktalarını işaretle
4. Şüpheli bölgeler:
   ├── USB-C konnektörü çevresi (USB 480Mbps harmonikleri)
   ├── +48V boost çevresi (PWM switching frekansı)
   ├── XMOS kristal osilatör
   └── I2S clock hattı

Tipik sorunlar ve çözümler:
┌──────────────────────────────┬──────────────────────────────────┐
│ Sorun                        │ Çözüm                            │
├──────────────────────────────┼──────────────────────────────────┤
│ USB emisyonu yüksek          │ Common-mode choke artır, shield  │
│ 48V switcher gürültüsü       │ Ferrit bead + snubber kondansatör│
│ Kristal harmonikleri         │ Guard ring + spread spectrum     │
│ I2S crosstalk                │ Ground via ekleme, 3W kuralı     │
└──────────────────────────────┴──────────────────────────────────┘
```

---

### 4.3 Gürültü Etkisi (Ses Kalitesi ↔ EMC)

```
Kritik kontrol: EMC çözümleri ses kalitesini bozuyor mu?

EMC eklentisi sonrası ölçüm:
├── THD+N: Değişim < ±0.0005%  → ✅ Onaylandı
├── Frekans yanıtı: Değişim < ±0.05 dB → ✅ Onaylandı
└── EIN: Değişim < ±1 dBu → ✅ Onaylandı

Eğer ses kalitesi bozulursa → EMC çözümünü gözden geçir
```

---

## BÖLÜM 5 — PCB Rev B Düzeltme Kriterleri

### 5.1 Rev A → Rev B Değişiklik Karar Matrisi

| Test | Sonuç | Aksiyon |
|------|-------|---------|
| EIN −130 dBu (hedef −131) | ⚠️ Marjinal | Preamp besleme LDO'sunu daha düşük gürültülü ile değiştir |
| THD+N 0.002% (hedef 0.0015%) | ⚠️ Marjinal | Ground plane via dansitesini artır |
| CMRR 72 dB (hedef 80 dB) | ❌ Başarısız | 6.81kΩ resistor toleransını ±0.01%'e düşür |
| USB dropout @ hub | ❌ Başarısız | Common-mode choke değerini artır |
| Phantom thump −65 dBFS | ⚠️ Marjinal | RC sabiti artır (220µF) |
| 48V emit. yüksek | ❌ Başarısız | Boost frekansı düşür + ferrit bead ekle |

---

### 5.2 Rev B Zorunlu Değişiklikler (Tahmini)

```
Beklenen Rev A → Rev B Delta:

1. PCB floorplan: Analog bölge ile +48V boost arasındaki mesafe artırıldı
2. LDO değişimi: AMS1117 → LP5907 (ultra-low noise, 6.3µVrms)
3. Phantom resistor: ±0.1% → ±0.05% eşleşme
4. Common-mode choke: TDK ACM2012 → Würth 744272 (daha yüksek attenuation)
5. I2S hatlarına ek GND via (crosstalk azaltma)
6. USB-C ESD koruması: TPD4E05U06 → PRTR5V0U2X (daha düşük kapasitans)
```

---

## BÖLÜM 6 — Faz 3 Go/No-Go Karar Tablosu

### Faz 4'e Geçiş Kriterleri

| Test | Geçme Kriteri | Ağırlık |
|------|---------------|---------|
| EIN | ≤ −129 dBu (min. kabul) | 🔴 Zorunlu |
| THD+N | ≤ 0.003% | 🔴 Zorunlu |
| Frekans yanıtı | ±1 dB (20Hz–20kHz) | 🔴 Zorunlu |
| USB enumerate | Win10 + macOS 12 | 🔴 Zorunlu |
| USB dropout | 0 / 24 saat | 🔴 Zorunlu |
| Auto Gain | Hedef ±3 dB içinde | 🟡 Önemli |
| Clip Safe | ≤ 5ms tepki | 🟡 Önemli |
| Phantom thump | < −60 dBFS | 🟡 Önemli |
| Linux uyumluluk | Temel kayıt çalışıyor | 🟢 Tercihli |
| EMC near-field | Limit altında | 🟡 Önemli |

```
Karar:
├── Tüm 🔴 geçti + 4/6 🟡 geçti → FAZ 4'E GEÇ ✅
├── 1 🔴 başarısız → PCB Rev B sonrası tekrar test ⚠️
└── 2+ 🔴 başarısız → Tasarım revizyonu gerekli ❌
```

---

## BÖLÜM 7 — Faz 3 Zaman Çizelgesi

```
AY 8   ├─[PCB Rev A montaj]─[Güç testi]─[Firmware yükleme]──────►
       │                                  [USB enum. testi]───────►
AY 9   ├────────────────────[Elektriksel ölçümler başlıyor]───────►
       │                    [USB stabilite 24h testi]──────────────►
       │                    [Auto Gain + Clip Safe fonksiyon test]─►
AY 10  ├───────────────────────────────[EMC near-field tarama]────►
       │                               [Sonuç analizi]────────────►
       │                               [Rev B değişiklik listesi]─►
       └────────────────────────────────────── [FAZ 3 RAPORU] ────►

Toplam test sayısı: ~47 test
Tahmini süre: 12 hafta (3 mühendis, paralel çalışma)
```

---

## BÖLÜM 8 — Faz 3 Teslimatları

| Belge | Sorumlu | Teslim |
|-------|---------|--------|
| Elektriksel Ölçüm Raporu | Test Müh. | Ay 9 sonu |
| USB Uyumluluk Matrisi | Firmware Müh. | Ay 9 sonu |
| EMC Pre-Compliance Tarama Raporu | Test Müh. | Ay 10 sonu |
| PCB Rev B Değişiklik Listesi | Analog + PCB Müh. | Ay 10 sonu |
| Faz 3 Go/No-Go Kararı | PM onayı | Ay 10 sonu |
