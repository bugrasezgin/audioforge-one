# 📄 AudioForge USB-C Interface — Teknik Spesifikasyon Belgesi
**Versiyon:** 1.0  
**Tarih:** 2026-04-28  
**Hazırlayan:** Analog Devre Müh. + Dijital Müh. + Ürün Yöneticisi  
**Onaylayan:** Proje Müdürü

---

## 1. Ürün Tanımı & Hedef

AudioForge USB-C Interface, ev stüdyosu ve yarı-profesyonel kullanıcıları hedef alan, pazardaki en önemli eksiklikleri gideren yüksek performanslı bir USB ses kartıdır.

**Temel ayrıştırıcı özellikler:**
- Yerleşik MIDI I/O
- 4 giriş kanalı (2× XLR+TRS Combo + 2× Hi-Z Enstrüman)
- Tam anodize alüminyum gövde
- Cihaz üstü DSP (FPGA tabanlı)
- İki bağımsız kulaklık çıkışı
- Linux'ta sürücüsüz (class-compliant) çalışma
- Hybrid güç (USB-C PD + opsiyonel DC giriş)

---

## 2. Hedef Teknik Performans Parametreleri

### 2.1 Preamp (Mikrofon Girişi)

| Parametre | Hedef Değer | Scarlett 2i2 Gen4 | Rakip Kıyaslama |
|-----------|-------------|-------------------|-----------------|
| **EIN (Equivalent Input Noise)** | **≤ −131 dBu** | −129 dBu | Midas M32: −133 dBu |
| **Gain Aralığı** | **10 dB – 65 dB** | 56 dB maks. | Universal Audio: 65 dB |
| **Max SPL (giriş)** | **≥ +10 dBu** | +8 dBu | — |
| **Frekans Yanıtı** | **20 Hz – 20 kHz (±0.1 dB)** | ±0.5 dB | — |
| **THD+N** | **≤ 0.0015%** | 0.0023% | API 512c: 0.0005% |
| **CMRR** | **≥ 80 dB @ 1 kHz** | 78 dB | — |
| **Phantom Power** | **+48V ±2V, per-channel** | +48V (global) | — |

### 2.2 Hat Girişi (Line Input)

| Parametre | Hedef Değer |
|-----------|-------------|
| Max giriş seviyesi | +22 dBu |
| Empedans | 10 kΩ (balanced) |
| THD+N | ≤ 0.002% |

### 2.3 Enstrüman Girişi (Hi-Z)

| Parametre | Hedef Değer |
|-----------|-------------|
| Giriş empedansı | ≥ 1 MΩ |
| Max giriş seviyesi | +12 dBu |
| Frekans yanıtı | 20 Hz – 20 kHz ±0.2 dB |

### 2.4 ADC/DAC Performansı

| Parametre | Hedef Değer | Notlar |
|-----------|-------------|--------|
| **Bit Derinliği** | **24-bit** | Kayıt & oynatma |
| **Örnekleme Hızı** | **44.1 / 48 / 88.2 / 96 / 176.4 / 192 kHz** | Tüm hızlar desteklenmeli |
| **ADC Dinamik Aralık** | **≥ 120 dB (A-weighted)** | TI PCM4222 veya AKM AK5578 hedef |
| **DAC Dinamik Aralık** | **≥ 122 dB (A-weighted)** | AKM AK4490 veya ESS Sabre hedef |
| **THD+N (DAC çıkışı)** | **≤ 0.001%** | — |

### 2.5 Çıkışlar

| Çıkış | Tip | Max Seviye | Empedans |
|-------|-----|------------|----------|
| Monitor Out L/R | Balanced TRS 6.35mm | +18 dBu | 100 Ω |
| Kulaklık 1 | 6.35mm TRS | 150 mW @ 32Ω | < 1 Ω |
| Kulaklık 2 | 6.35mm TRS | 100 mW @ 32Ω | < 1 Ω |
| MIDI Out | TIN-5 DIN | — | 220 Ω serisi |

### 2.6 Gecikme (Latency)

| Ölçüm | Hedef |
|-------|-------|
| USB Round-trip latency @ 96kHz / 64 sample | ≤ 4 ms |
| USB Round-trip latency @ 48kHz / 128 sample | ≤ 6 ms |
| Donanım direct monitor gecikmesi | 0 ms (analog loopback) |

---

## 3. Donanım Özellikleri

### 3.1 Giriş/Çıkış Yapısı

```
ÖN PANEL
┌──────────────────────────────────────────────────────────┐
│  [XLR/TRS Ch1]  [XLR/TRS Ch2]  [Hi-Z Ch3]  [Hi-Z Ch4]  │
│  [GAIN 1]       [GAIN 2]        [GAIN 3]     [GAIN 4]    │
│  [48V Ch1] [48V Ch2]  [AIR] [SAFE]  [INPUT METERS 1-4]  │
│  [HP1 VOL ──────O]    [HP2 VOL ──O]   [MONITOR VOL ──O]  │
│  [HP1 OUT]            [HP2 OUT]        [DIRECT MON]       │
└──────────────────────────────────────────────────────────┘

ARKA PANEL
┌──────────────────────────────────────────────────────────┐
│  [USB-C]  [DC IN 12V]  [MON OUT L]  [MON OUT R]          │
│  [MIDI IN]  [MIDI OUT]  [WORDCLOCK OUT*]                  │
└──────────────────────────────────────────────────────────┘
* Opsiyonel, Rev B için
```

### 3.2 Kontroller & Göstergeler

| Kontrol | Tip | Açıklama |
|---------|-----|----------|
| Gain Knobs (×4) | Alps RK09 serisi rotary | Yüksek kalite, uzun ömürlü |
| Monitor Volume | Büyük çaplı encoder (60mm) | Ana çıkış kontrolü |
| HP1 / HP2 Volume | 40mm rotary | Bağımsız kulaklık |
| 48V Anahtarı (×2) | Işıklı push-button | Per-channel phantom power |
| Air Modu | Işıklı toggle | Preamp karakteri değiştir |
| Clip Safe | Işıklı toggle | Otomatik pikten kurtarma |
| Direct Monitor | 3-pozisyon switch | Off / Mono / Stereo |
| LED Metreler | 6-segment × 4 kanal | Sinyal + Clip göstergesi |
| USB Bağlantı LED | Tek renk | Bağlantı durumu |

### 3.3 Güç Yönetimi

| Mod | Açıklama |
|-----|----------|
| **USB-C Bus Power** | USB PD 5V/3A veya USB 3.0 900mA; tüm özellikler aktif |
| **DC Giriş (Opsiyonel)** | 12V/1A center-positive; preamp ek head room'u için |
| Güç tüketimi (maks.) | ≤ 4.5W @ 5V USB |

---

## 4. Yazılım & Firmware Gereksinimleri

### 4.1 USB Audio Class 2.0 (UAC2)

- **Sürücüsüz çalışma:** Windows 10+, macOS 10.14+, Linux (kernel 4.4+)
- **Windows ASIO:** Özel ASIO sürücüsü — 64 sample buffer desteği
- **WDM/WASAPI:** Windows için tam destek
- **Core Audio:** macOS tam destek

### 4.2 Routing Matrix

```
Giriş 1-4 (fiziksel) ─┐
                        ├──► Yazılım Routing Matrix (8×8) ──► USB 1-8 (Host'a)
FPGA DSP Kanalları  ───┤                                   ──► Monitor Mix
Loopback Kanalları  ───┘                                   ──► HP1 Mix
                                                           ──► HP2 Mix
```

### 4.3 Companion App Özellikleri

| Özellik | Açıklama |
|---------|----------|
| Gain Control | Yazılımdan gain ayarı (donanım knob'u override olmadan) |
| Routing Matrix GUI | Sürükle-bırak kanal yönlendirme |
| EQ (FPGA DSP) | 4-band parametrik EQ, per-channel |
| Reverb / Comp | Basit cihaz üstü efektler (FPGA) |
| Firmware Update | OTA firmware güncelleme |
| Metering | Gerçek zamanlı sinyal seviyeleri |
| Platform | Windows 10+, macOS 12+ |

---

## 5. Fiziksel & Mekanik Özellikler

| Parametre | Hedef |
|-----------|-------|
| Gövde malzemesi | Anodize alüminyum (6061-T6) |
| Boyutlar | ≤ 175mm × 100mm × 50mm (G×D×Y) |
| Ağırlık | ≤ 600g |
| Renk | Space Gray / Matte Black (iki seçenek) |
| Knob malzeme | Metal (alüminyum, sertle epoksi başlık) |
| Çalışma sıcaklığı | 0°C – 40°C |
| Saklama sıcaklığı | −20°C – 70°C |

---

## 6. Uyumluluk & Sertifikasyon Hedefleri

| Sertifika | Gereklilik |
|-----------|-----------|
| **CE** | Avrupa pazarı için zorunlu (EMC + LVD) |
| **FCC Part 15 Class B** | ABD pazarı |
| **RoHS 3** | Zararlı madde kısıtlaması |
| **UKCA** | İngiltere pazarı |
| **USB-IF Sertifikasyonu** | USB-C uyumluluk logosu |

---

## 7. Hedef Maliyet Yapısı

| Bileşen | Hedef BOM Maliyeti |
|---------|--------------------|
| Analog devre (preamp, phantom, gain) | ~$18 |
| ADC (4-kanal) | ~$12 |
| DAC (stereo, kulaklık amp dahil) | ~$8 |
| USB Audio Controller | ~$6 |
| FPGA (DSP) | ~$10 |
| Konnektörler (XLR, TRS, USB-C, MIDI) | ~$9 |
| Pasif komponentler | ~$5 |
| PCB (6-layer, 2oz copper) | ~$8 |
| Mekanik gövde (alüminyum CNC) | ~$22 |
| Knob & panel | ~$7 |
| LED, buton, switch | ~$4 |
| Ambalaj & aksesuar | ~$5 |
| **Toplam BOM Hedefi** | **~$114** |
| Hedef satış fiyatı | $279 – $329 USD |

---

## 8. Rekabetçi Konumlandırma

| Özellik | **AudioForge** | Scarlett 2i2 Gen4 | UA Volt 2 | PreSonus Studio 24c |
|---------|---------------|-------------------|-----------|---------------------|
| Giriş sayısı | **4** | 2 | 2 | 2 |
| MIDI I/O | **✅ Yerleşik** | ❌ | ❌ | ❌ |
| Kulaklık çıkışı | **2 (bağımsız)** | 1 | 1 | 1 |
| Gövde | **Tam alüminyum** | Plastik üst | Tam metal | Plastik |
| Donanım DSP | **✅ FPGA** | ❌ | ❌ | ❌ |
| Per-channel 48V | **✅** | ❌ (global) | ✅ | ✅ |
| Linux class-comp | **✅** | Kısmi | ✅ | ✅ |
| EIN | **−131 dBu** | −129 dBu | −129 dBu | −128 dBu |
| Fiyat | **$279–329** | ~$220 | ~$200 | ~$150 |

---

## 9. Açık Sorular & Kararlar (Faz 1 için)

> [!IMPORTANT]
> **Karar Gerekli — FPGA Seçimi:** Lattice iCE40 (düşük güç, basit DSP) mi yoksa Intel/Altera MAX10 (daha güçlü, daha pahalı) mı? Bütçe ve DSP karmaşıklık hedefine göre karar verilmeli.

> [!IMPORTANT]
> **Karar Gerekli — ADC/DAC:** AKM (Asahi Kasei) veya ESS Technology (Sabre) serisi? AKM'nin 2021 fabrika yangını sonrası tedarik istikrarı değerlendirilmeli.

> [!NOTE]
> **Wordclock Çıkışı:** Sadece Rev B'ye ertelenebilir; hedef kullanıcı segmenti için kritik olmayabilir.
