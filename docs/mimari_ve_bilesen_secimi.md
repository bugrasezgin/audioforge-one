# 🔧 AudioForge ONE — Faz 1-B: Mimari & Faz 1-C: Bileşen Seçimi
**Ürün:** AudioForge ONE (Solo Gen 4 rakibi)  
**Üretim Modeli:** Çin üretimi (JLCPCB/PCBWay) + Türkiye/Avrupa distribüsyonu  
**Tarih:** 2026-04-28

---

## BÖLÜM 1 — Sinyal Zinciri Mimarisi (Faz 1-B)

### 1.1 Üst Düzey Blok Diagram

```
════════════════════════════════════════════════════════════════════
                     AUDIOFORGE ONE — SİNYAL ZİNCİRİ
════════════════════════════════════════════════════════════════════

  ANALOG GİRİŞ KATMANI
  ┌─────────────────────────────────────────────────────────────┐
  │                                                             │
  │  [XLR/TRS Ch1] ──► [RF Filter] ──► [Phantom +48V Switch]   │
  │                                         │                   │
  │  [Hi-Z Ch2]    ──► [Empedans Buf.] ─────┘                   │
  │                                         │                   │
  └─────────────────────────────────────────┼───────────────────┘
                                            │
  PREAMP KATMANI                            ▼
  ┌─────────────────────────────────────────────────────────────┐
  │                                                             │
  │  ┌─────────────────────────────────────┐                    │
  │  │         THAT1512 Preamp IC          │                    │
  │  │  • Kazanç: 10–65 dB (dijital pot.)  │                    │
  │  │  • EIN: 1 nV/√Hz @ 60dB gain        │                    │
  │  │  • CMRR: >80 dB                     │                    │
  │  │  • Dahili Clip Detect Devresi       │                    │
  │  └───────────────┬─────────────────────┘                    │
  │                  │                                          │
  │  ┌───────────────▼──────────────┐                          │
  │  │   Auto Gain / Clip Safe      │ ◄── STM32G0 MCU          │
  │  │   (Dijital Kazanç Kontrolü)  │     (Gain algorithm)     │
  │  └───────────────┬──────────────┘                          │
  │                  │                                          │
  └──────────────────┼──────────────────────────────────────────┘
                     │
  ADC KATMANI        ▼
  ┌─────────────────────────────────────────────────────────────┐
  │                                                             │
  │  ┌──────────────────────────────────┐                       │
  │  │    ESS ES9822Pro ADC             │                       │
  │  │    (veya TI PCM1863)             │                       │
  │  │  • 24-bit / 192 kHz              │                       │
  │  │  • 120 dB Dinamik Aralık         │                       │
  │  │  • I2S / TDM çıkış              │                       │
  │  └───────────────┬──────────────────┘                       │
  │                  │ I2S                                      │
  └──────────────────┼──────────────────────────────────────────┘
                     │
  USB CONTROLLER     ▼
  ┌─────────────────────────────────────────────────────────────┐
  │                                                             │
  │  ┌────────────────────────────────────────────────────┐     │
  │  │              XMOS XU316                            │     │
  │  │  • USB Audio Class 2.0 (UAC2)                      │     │
  │  │  • 24-bit/192kHz input + output                    │     │
  │  │  • Asenkron USB transfer (düşük jitter)            │     │
  │  │  • Loopback kanalları                              │     │
  │  │  • Firmware: Auto Gain + Clip Safe sinyali         │     │
  │  │  • Sürücüsüz: Win10+ / macOS / Linux               │     │
  │  └────────┬────────────────────────────┬───────────────┘     │
  │           │ USB-C                      │ I2S/TDM            │
  │           │                            │                    │
  └───────────┼────────────────────────────┼────────────────────┘
              │                            │
              ▼                            ▼
         [HOST PC]              DAC / ÇIKIŞ KATMANI
                      ┌──────────────────────────────────────┐
                      │                                      │
                      │  ┌────────────────────────────────┐  │
                      │  │  ESS ES9023P DAC               │  │
                      │  │  • 24-bit / 192 kHz            │  │
                      │  │  • 112 dB Dinamik Aralık       │  │
                      │  │  • I2S giriş                   │  │
                      │  └──────────┬─────────────────────┘  │
                      │             │                         │
                      │  ┌──────────▼──────────────────────┐  │
                      │  │  Analog Çıkış Katmanı           │  │
                      │  │  • Monitor Out L/R (balanced)   │  │
                      │  │  • HP1 Out (OPA1688 amp)        │  │
                      │  │  • HP2 Out (OPA1688 amp)        │  │
                      │  └─────────────────────────────────┘  │
                      └──────────────────────────────────────┘
```

---

### 1.2 Güç Yönetimi Mimarisi

```
[USB-C 5V] ──► [USB PD Controller] ──► [LDO Reg. 3.3V] ──► Digital ICs
                                    └──► [Charge Pump]  ──► ±15V Analog Rail
                                                        ──► [+48V Boost]  ──► Phantom Power
                         
[DC IN 12V Opsiyonel] ──► [Diode OR] ──► Paralel besleme (Ana güç gibi davranır)
```

**Güç Rayları:**
| Ray | Voltaj | Kullanım |
|-----|--------|---------|
| VBUS | 5V | USB giriş |
| DVDD | 3.3V | XMOS, MCU, dijital ICs |
| AVDD+ | +12V / +15V | Preamp analog, opamp |
| AVDD- | -12V / -15V | Opamp negatif ray |
| PVDD | +48V | Phantom power |

---

### 1.3 Sinyal Akış Tablosu

| Kaynak | Yol | Hedef |
|--------|-----|-------|
| XLR Mic | RF Filter → Phantom → THAT1512 → ES9822Pro ADC → XMOS → USB | PC Kayıt |
| Hi-Z Enstrüman | Empedans Buffer → THAT1512 → ES9822Pro → XMOS → USB | PC Kayıt |
| PC Oynatma | USB → XMOS → ES9023P DAC → Monitor Out | Monitörler |
| PC Oynatma | USB → XMOS → ES9023P DAC → OPA1688 → HP1 Out | Kulaklık 1 |
| PC Oynatma | USB → XMOS → ES9023P DAC → OPA1688 → HP2 Out | Kulaklık 2 |
| Loopback | PC Audio → XMOS → USB (sanal kanal) | Streaming |
| Direct Monitor | Preamp Çıkış → Analog Mix → HP / Monitor (sıfır gecikme) | Anlık izleme |

---

## BÖLÜM 2 — Bileşen Seçimi (Faz 1-C)

### 2.1 🎤 Preamp IC

#### ✅ Tercih: THAT1512
| Parametre | Değer |
|-----------|-------|
| EIN @ 0 dB kazanç | **34 nV/√Hz** (en iyi değer bu sınıfta) |
| EIN @ 60 dB kazanç | **1 nV/√Hz** |
| THD+N @ 60dB | **0.005%** |
| Bant genişliği @ G=100 | **7 MHz** |
| Tedarik gerilimi | ±5V – ±18V |
| Paket | SOIC-16 (kolay PCB entegrasyonu) |
| Birim fiyat (100 adet) | ~$3.80 |

> **Neden THAT1512?** SSM2019 ve INA217'den açıkça üstün. Auto Gain için dijital potansiyometre ile gain yapısı kolayca kontrol edilebilir.

#### 🔄 Yedek: THAT1510
- SSM2019/INA217 ile pin-uyumlu
- Eğer tedarik sorunu olursa fallback
- Fiyat: ~$3.20 / adet

---

### 2.2 📡 ADC (Analog → Dijital)

#### ✅ Tercih: ESS ES9822Pro
| Parametre | Değer |
|-----------|-------|
| Çözünürlük | 24-bit |
| Maksimum örnekleme | 192 kHz |
| Dinamik aralık | 120 dB (A-weighted) |
| THD+N | -103 dB |
| Kanal sayısı | 2 (stereo — Ch1 + Ch2 beraber) |
| Arayüz | I2S / LJ / RJ |
| Güç tüketimi | ~25 mW |
| Paket | QFN-32 |
| Birim fiyat (100 adet) | ~$4.50 |

#### 🔄 Yedek: TI PCM1863
- 2-kanal, 24-bit/192kHz, 105 dB DNR
- Çin tedarik zincirinde çok yaygın
- JLCPCB basic library'de mevcut olabilir
- Fiyat: ~$3.20 / adet

---

### 2.3 🔊 DAC (Dijital → Analog)

#### ✅ Tercih: ESS ES9023P
| Parametre | Değer |
|-----------|-------|
| Çözünürlük | 24-bit |
| Maksimum örnekleme | 192 kHz |
| Dinamik aralık | 112 dB |
| THD+N | -100 dB |
| Çıkış tipi | Fark. analog çıkış |
| Güç tüketimi | ~18 mW |
| Paket | QFN-20 |
| Birim fiyat (100 adet) | ~$3.20 |

#### 🔄 Yedek: AKM AK4493EQ
- 32-bit/768kHz, 128 dB DNR — üst sınıf
- Fiyat ~$6.50 — biraz pahalı
- AKM fabrika yangını sonrası iyileşti ama stok riski var

---

### 2.4 🖥️ USB Audio Controller

#### ✅ Tercih: XMOS XU316
| Parametre | Değer |
|-----------|-------|
| Mimari | 16-core RISC, 2400 MIPS |
| USB | USB 2.0 High-Speed, Audio Class 2.0 |
| Maks. çözünürlük | 384kHz / 32-bit |
| I2S kanalları | 8× giriş + 8× çıkış |
| Asenkron transfer | ✅ (düşük jitter için kritik) |
| Paket | TQFP-128 veya QFN-60 |
| Firmware | XMOS XTC toolchain (C/C++) |
| Birim fiyat (100 adet) | ~$10–14 |
| Birim fiyat (1000 adet) | ~$7–9 |

> **Neden XU316?** Scarlett, Arturia, PreSonus gibi profesyonel ses kartlarının büyük çoğunluğu XMOS kullanıyor. UAC2 + Auto Gain + Clip Safe algoritması burada çalışacak.

#### 🔄 Yedek: C-Media CM6533
- Çok daha ucuz (~$2–3), ama performans sınırlı
- Maks. 96kHz, UAC 1.0 — **yetersiz**, yalnızca maliyet kısıtı kritik olursa

---

### 2.5 🧠 Ana MCU (Yardımcı Kontrolör)

#### ✅ Tercih: STM32G071
| Parametre | Değer |
|-----------|-------|
| Çekirdek | ARM Cortex-M0+ @ 64 MHz |
| Flash | 128 KB |
| RAM | 36 KB |
| I2C / SPI / UART | ✅ |
| ADC | 12-bit, dahili |
| Görev | Gain knob okuma, LED kontrol, Auto Gain algoritması, XMOS ile haberleşme |
| Paket | LQFP-32 |
| Birim fiyat (100 adet) | ~$1.20 |

---

### 2.6 ⚡ Güç Yönetimi

| Bileşen | Parça | Görev | Fiyat |
|---------|-------|-------|-------|
| USB PD Controller | HUSB311 veya IP2721 | USB-C PD anlaşması (5V/3A) | ~$0.80 |
| +3.3V LDO | AMS1117-3.3 | Dijital besleme | ~$0.15 |
| ±12V Rail | NCP1406 (boost) + inverter | Analog preamp beslemesi | ~$1.50 |
| +48V Boost | LM3478 + MOSFET | Phantom power üretimi | ~$1.80 |
| Koruma | TPD4E05U06 | USB-C ESD koruması | ~$0.60 |

---

### 2.7 🔌 Konnektörler & Mekanik

| Parça | Model/Tip | Fiyat (adet) |
|-------|-----------|-------------|
| XLR/TRS Combo (Ch1) | Neutrik NCJ6FI-S veya muadil | ~$2.50 |
| Hi-Z (6.35mm TRS, Ch2) | Neutrik NMJ6HCD2 | ~$1.20 |
| Monitor Out L/R | 6.35mm TRS × 2 | ~$0.80 × 2 |
| HP1 Out | 6.35mm TRS | ~$0.80 |
| HP2 Out | 6.35mm TRS | ~$0.80 |
| USB-C | Amphenol DX07 veya GCT USB4135 | ~$0.60 |
| DC Jack (opsiyonel) | 2.1mm barrel jack | ~$0.30 |

---

## BÖLÜM 3 — Güncellenmiş BOM (Çin Üretimi ile)

### 3.1 Bileşen Maliyeti

| Kategori | Bileşen | Adet | Birim (100 lot) | Toplam |
|----------|---------|------|-----------------|--------|
| Preamp | THAT1512 | 1 | $3.80 | $3.80 |
| ADC | ESS ES9822Pro | 1 | $4.50 | $4.50 |
| DAC | ESS ES9023P | 1 | $3.20 | $3.20 |
| USB Controller | XMOS XU316 | 1 | $12.00 | $12.00 |
| MCU | STM32G071 | 1 | $1.20 | $1.20 |
| Güç | IP2721 + LM3478 + LDO | – | – | $3.80 |
| Kulaklık Amp | TI OPA1688 × 2 | 2 | $1.50 | $3.00 |
| Pasif komponentler | Dirençler, kapasitörler | – | – | $3.50 |
| Konnektörler | XLR+TRS Combo + Jack'lar | 6 | – | $7.40 |
| Buton/Knob/LED | Alps encoder × 3, buton, LED | – | – | $4.20 |
| **PCB (4-layer, JLCPCB)** | 100×150mm | 1 | **$4.50** | $4.50 |
| **JLCPCB Assembly** | SMT montaj | – | ~$5.00 | $5.00 |
| **Alüminyum Gövde (CNC, Çin)** | Anodize 6061-T6 | 1 | **$14.00** | $14.00 |
| Ambalaj & aksesuar | Kutu, USB-C kablo, guide | 1 | $3.50 | $3.50 |
| **TOPLAM BOM (100 adet lot)** | | | | **~$73.60** |
| **TOPLAM BOM (1000 adet lot)** | | | | **~$58–62** |

> **Not:** Çin üretimi ile önceki $65–75 hedefine kıyasla %15–20 tasarruf sağlandı.

### 3.2 Hedef Fiyatlandırma

| Senaryo | BOM | Hedef Satış | Brüt Marj |
|---------|-----|-------------|-----------|
| 100 adetlik pilot seri | ~$73.60 | $149 | ~%51 |
| 1000 adetlik seri üretim | ~$60 | $149–169 | ~%60–64 |
| Türkiye (TL) | ~2.800 TL | ~5.500–6.000 TL | ~%52–58 |

---

## BÖLÜM 4 — Üretim Modeli (Çin + Distribüsyon)

### 4.1 Üretim Ortağı Adayları

| Firma | Hizmet | Not |
|-------|--------|-----|
| **JLCPCB** | PCB üretim + SMT montaj | Pilot ve seri için uygun |
| **PCBWay** | PCB + tam turnkey assembly | Daha esnek, biraz pahalı |
| **Shenzhen ODM fabrika** | Tam ürün üretimi (gövde dahil) | 1000+ adet için ideal |
| **Neutrik (Çin deposu)** | XLR/TRS konnektörler | Avrupa'dan %40 ucuz |

### 4.2 Distribüsyon Zinciri

```
[Çin Fabrika] ──► [Shenzhen → İstanbul Hava Kargo]
                            │
                   ┌────────┴────────┐
                   │                 │
            [TR Distribütör]   [AB Distribütör]
            (Dore Müzik,        (Gear4Music,
             Sesçi Baba,         Thomann benzeri
             yerel mağaza)       yerel ortaklar)
```

### 4.3 Lojistik & Gümrük Notları

| Konu | Detay |
|------|-------|
| Türkiye gümrük tarifesi | Elektronik ses ekipmanı: %0 (HS 8543.20) + %20 KDV |
| CE sertifikasyonu | AB pazarı için zorunlu; Çin'de akredite lab'da alınabilir (SGS, TÜV) |
| TSE/CE kombine | Türkiye için CE yeterli (TSE karşılıklı tanıma anlaşması) |
| Teslimat süresi | Üretim + kargo: 8–12 hafta (ilk sipariş) |
| MOQ (minimum sipariş) | JLCPCB: 5 adet; ODM fabrika: genellikle 500–1000 adet |

---

## BÖLÜM 5 — Açık Teknik Kararlar

> [!IMPORTANT]
> **Karar 1 — Preamp Gain Yapısı:** THAT1512 ile Auto Gain için dijital potansiyometre (Microchip MCP4131) mi, yoksa MCU'dan PWM kontrollü analog devre mi? Dijital pot daha temiz ama MCU PWM daha ucuz.

> [!IMPORTANT]
> **Karar 2 — Direct Monitor Yolu:** Preamptan gelen sinyalin doğrudan HP/Monitor çıkışına analog yönlendirilmesi (0ms gecikme) için analog miks devresi mi, yoksa XMOS üzerinden dijital loopback (<1ms) mı? Kalite vs. maliyet tradeoff'u.

> [!NOTE]
> **Karar 3 — HP2 Kaynağı:** İkinci kulaklık çıkışı (HP2) bağımsız ses kontrolü ile mi gelecek? Eğer evet, ayrı bir volume pot ve OPA1688 gerekiyor (zaten planlandı — onay bekleniyor).
