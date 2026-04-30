# 🔬 AudioForge ONE — Faz 1.5: Pre-PCB Doğrulama
**Süre:** 4–5 Hafta (Ay 3 sonu – Ay 4 başı, Faz 2 öncesi)  
**Amaç:** PCB siparişi vermeden önce kritik riskleri ele — tasarım hataları erken yakalanır  
**Toplam Ekipman Maliyeti:** ~$345  
**Sorumlu:** Analog Müh. + Dijital Müh. + Firmware Müh. (paralel çalışma)

---

## GENEL ÇALIŞMA PLANI

```
HAFTA 1    HAFTA 2    HAFTA 3    HAFTA 4    HAFTA 5
───────────────────────────────────────────────────
[LTSpice Simülasyon ──────────►]
           [XMOS Eval Board ────────────────►]
           [Breadboard Prototip ────────►]
                      [STM32 + MCP4131 ─────►]
                                        [ENTEGRASYON]
                                        [Go/No-Go]
                                              │
                                              ▼
                                        PCB Rev A Sipariş
```

---

## KOL 1 — LTSpice Simülasyonu
**Sorumlu:** Analog Devre Mühendisi  
**Süre:** Hafta 1–2  
**Araç:** LTSpice XVII (ücretsiz) / KiCad Spice  
**Ekipman Maliyeti:** $0

### Sim 1.1 — THAT1512 Kazanç Doğrulaması

```
Simüle edilecek devre:
• THAT1512 model (THAT Corp SPICE modeli — websitesinden indir)
• MCP4131 yerine: değişken direnç (Rg: 15Ω – 5kΩ arası)
• Giriş: 1kHz, −40dBV sinyal
• Besleme: ±12V

Kontrol edilecekler:
□ G=10dB → 40dB → 65dB kazanç adımları doğru mu?
□ Çıkış klibi olmadan max swing: ±10V?
□ -3dB nokta: ≥ 50kHz @ G=60dB?
□ CMRR simülasyonu: ≥ 80dB @ 1kHz?

Geçme kriteri: Kazanç formülü ±0.5dB tutarlılık
```

### Sim 1.2 — Phantom Power Soft-Start

```
Simüle edilecek devre:
• LM3478 boost (veya muadil SPICE modeli)
• Soft-start: 10kΩ + 100µF RC
• Yük: 2 × 6.81kΩ (iki mikrofon sim.)

Kontrol edilecekler:
□ +48V'a ulaşma süresi: 0.8–1.2 saniye?
□ Pik aşım (overshoot): ≤ +52V?
□ Ani kapama geçici: < 5V pik?
□ Ripple @ tam yük: < 500mVpp?

Geçme kriteri: Thump simülasyonu < −60dBFS eşdeğeri
```

### Sim 1.3 — OPA1688 Kulaklık Amp

```
Simüle edilecek:
• OPA1688 SPICE modeli (TI'dan indir)
• Yük: 32Ω (kulaklık sim.)
• Giriş: 1kHz, değişken genlik

Kontrol edilecekler:
□ 150mW @ 32Ω sağlanabiliyor mu?
□ THD+N @ 150mW: < 0.001%?
□ Kararlılık: Fazör marjı ≥ 45°?
□ Kısa devre koruması çalışıyor mu?
```

### Sim 1.4 — +48V Boost Devre Verimliliği

```
• Verimlilik hesabı: Pout/Pin
• Hedef: ≥ 80% verimlilik
• USB 5V'dan 48V üretimi için çekilen akım: ≤ 60mA?
  (USB 900mA limitinin içinde kalmalı)
• Termal analiz: L1 bobin ısısı hesabı
```

**Sim Teslim Çıktıları:**
- LTSpice proje dosyaları (Git'e yükle)
- Her sim için ekran görüntüsü raporu
- Sorunlu parametreler ve önerilen düzeltmeler

---

## KOL 2 — XMOS Eval Board (USB + Firmware)
**Sorumlu:** Firmware Mühendisi  
**Süre:** Hafta 2–5  
**Ekipman:**

| Malzeme | Model | Fiyat |
|---------|-------|-------|
| XMOS Eval Board | XK-EVK-XU316 | ~$180 |
| I2S ADC Eval | TI PCM1865EVM | ~$49 |
| I2S DAC Eval | TI PCM5102A breakout | ~$8 |
| Jumper kablo seti | — | ~$5 |
| **Toplam** | | **~$242** |

### Fw 2.1 — Geliştirme Ortamı Kurulumu

```
Adımlar:
1. XMOS XTC Tools indir (xmos.com, ücretsiz)
2. lib_xua GitHub'dan klonla:
   git clone https://github.com/xmos/lib_xua
3. XMOS referans tasarımı indir:
   app_usb_aud_xk_316_mc (XK-AUDIO-316-MC için)
4. Kendi board config dosyamızı oluştur:
   → AudioForge ONE için özel conf_audio.h
5. Build ve flash et:
   xmake && xflash --target XK-EVK-XU316 bin/app.xe

Ortam kontrolü:
□ Build başarılı mı?
□ Eval board LED'i yanıyor mu?
□ USB bağlandı mı?
```

### Fw 2.2 — UAC2 Enumeration Testi

```
Adımlar:
1. Eval board'u Windows 10 PC'ye USB-C ile bağla
2. Aygıt Yöneticisi → "AudioForge ONE" görünmeli
   (conf_usb.h'da USB_VENDOR_STRING ayarlandı)
3. macOS'ta: Sistem Tercihleri → Ses → "AudioForge ONE"
4. Ubuntu: aplay -l → kart listesinde görünmeli

Test matrisi:
□ Windows 10 enumerate     ✅/❌
□ Windows 11 enumerate     ✅/❌
□ macOS 12 enumerate       ✅/❌
□ Ubuntu 22.04 enumerate   ✅/❌
□ iOS (Lightning adapter)  ✅/❌
```

### Fw 2.3 — I2S ADC/DAC Entegrasyon Testi

```
Bağlantı şeması:
XK-EVK-XU316           PCM1865EVM (ADC)
   I2S BCLK  ──────────► BCK
   I2S LRCK  ──────────► LRCK
   I2S DIN   ◄──────────► DOUT
   3.3V      ──────────► VDD
   GND       ──────────► GND
   I2C SDA   ──────────► SDA  (codec init için)
   I2C SCL   ──────────► SCL

XK-EVK-XU316           PCM5102A (DAC)
   I2S BCLK  ──────────► BCK
   I2S LRCK  ──────────► LRCK
   I2S DOUT  ──────────► DIN
   3.3V      ──────────► VDD
   GND       ──────────► GND

Test:
1. Mikrofon → PCM1865EVM giriş → eval board → USB → PC kayıt
2. PC oynatma → USB → eval board → PCM5102A → kulaklık
□ Kayıt çalışıyor mu?
□ Oynatma çalışıyor mu?
□ 96kHz çalışıyor mu?
□ Gürültü / artefakt var mı?
```

### Fw 2.4 — Latency Testi (Eval Board ile)

```
T3.1 prosedürünü uygula (eval board üzerinde):
→ Hedef: ≤ 4ms @ 96kHz / 64 sample

Not: Eval board latency, gerçek PCB ile aynı olacak
(XMOS'un USB stack'i sabittir, PCB layout latency'yi etkilemez)

□ 96kHz / 64 sample: ___ ms  (Hedef ≤4ms)
□ 48kHz / 128 sample: ___ ms (Hedef ≤8ms)
```

### Fw 2.5 — Auto Gain & Clip Safe Firmware Geliştirme

```
Eval board üzerinde geliştir ve test et:
• Auto Gain: Simüle edilmiş RMS verisi ile algoritma çalıştır
• Clip Safe: GPIO interrupt simüle et (buton ile)
• MCP4131 SPI: Eval board SPI pinlerine bağla

□ Auto Gain: 10sn içinde −18dBFS ±3dB'e kilitleniyor mu?
□ Clip Safe: < 5ms tepki süresi?
□ SPI MCP4131 haberleşme stabil mi?
□ UART: STM32 Nucleo ile haberleşme çalışıyor mu?
```

---

## KOL 3 — Breadboard Analog Prototip
**Sorumlu:** Analog Devre Mühendisi  
**Süre:** Hafta 2–4  
**Ekipman:**

| Malzeme | Fiyat |
|---------|-------|
| THAT1512 (5 adet) | ~$20 |
| OPA1688 (5 adet) | ~$15 |
| MCP4131 (5 adet) | ~$8 |
| Breadboard (büyük) | ~$12 |
| ±12V PSU (lab güç kaynağı) | Mevcut / ~$40 |
| Direnç/kondansatör seti | ~$15 |
| XLR dişi konnektör (breadboard için) | ~$8 |
| **Toplam** | **~$78–$118** |

### Bb 3.1 — Temel THAT1512 Devresi

```
Breadboard kurulumu:
1. ±12V bağla (harici lab güç kaynağı)
2. THAT1512 breadboard'a yerleştir (SOIC→DIP adaptör)
3. Kazanç direnci: 500Ω (sabit, ~40dB için)
4. Güç dekuplaj: 100nF + 10µF her rail
5. Çıkışa 600Ω yük direnci bağla

Test sinyali: Telefon → 3.5mm → XLR adaptör → giriş
Çıkış: APx515 veya ses kartı girişi

□ Sinyal geçiyor mu? (osiloskop veya DAW)
□ Kazanç yaklaşık 40dB mi?
□ Belirgin distorsiyon yok mu?
□ Çıkış DC offset: < 50mV?
```

### Bb 3.2 — MCP4131 Kazanç Kontrolü

```
1. STM32 Nucleo'yu breadboard'a bağla (SPI)
2. MCP4131'i THAT1512'nin Rg yerine bağla
3. STM32'den SPI komutu gönder: adım 0 → 127
4. Her adımda kazanç ölç

□ 128 adımın tamamı çalışıyor mu?
□ Kazanç değişimi lineer (log scale)?
□ SPI haberleşme stabil (osiloskop ile kontrol)?
□ Kazanç aralığı: 10dB – 65dB arası erişilebiliyor mu?
```

### Bb 3.3 — Temel THD+N ve Frekans Yanıtı

```
Not: Breadboard ölçümleri PCB'den 10-15dB daha gürültülü olacak.
Amaç: Konsept doğrulama, kesin performans değil.

Prosedür (T2.2 ve T2.3'ü uygula — beklenti düşürülmüş):
□ THD+N @ 1kHz: ≤ 0.05% (breadboard toleransı)
□ Frekans yanıtı: ±3dB (20Hz–20kHz) — konsept doğrulama
□ Belirgin harmonik distorsiyon yok (kulakla dinleme)

Başarısız aksiyon:
→ THD çok yüksekse: Güç kaynağı gürültüsünü kontrol et
→ Frekans kıvrımı varsa: Kapasitör değerlerini gözden geçir
```

### Bb 3.4 — OPA1688 Kulaklık Amp

```
1. OPA1688'i breadboard'a kur
2. Giriş: DAC eval board çıkışı (veya telefon)
3. Yük: 32Ω direnç (kulaklık sim.)
4. Volume: 10kΩ pot

□ 32Ω yükte sesli çalışma (klipmeden)?
□ 250Ω kulaklık bağlandığında yeterli ses?
□ Isınma sorunu yok (dokunulabilir sıcaklık)?
□ İnsan kulağıyla bozulma yok mu?
```

---

## KOL 4 — STM32 Nucleo + Algoritma Testi
**Sorumlu:** Firmware Mühendisi (XMOS ile paralel)  
**Süre:** Hafta 3–4  
**Ekipman:**

| Malzeme | Model | Fiyat |
|---------|-------|-------|
| STM32 Nucleo-G071RB | — | ~$15 |
| MCP4131 (zaten yukarıda) | — | — |
| **Toplam** | | **~$15** |

### Alg 4.1 — Auto Gain Algoritması

```
Test Yöntemi:
1. Nucleo'ya Auto Gain kodunu yükle
2. UART üzerinden simüle edilmiş RMS değerleri gönder
3. Algoritmanın gain ayarlamasını gözlemle (SPI → MCP4131 → LED)

Senaryo testleri (seri terminalde):
Send: RMS=-30dBFS → Gain artmalı ✅
Send: RMS=-18dBFS → Sabit kalmalı ✅  
Send: RMS=-5dBFS  → Gain düşmeli ✅
Send: RMS=-18,-18,-18 (3 kez) → KİLİTLENDİ mesajı ✅

□ 10sn içinde kilitlenme: ✅/❌
□ Knob override (GPIO simülasyonu): ✅/❌
□ Gain sınır koruması (10dB–65dB): ✅/❌
```

### Alg 4.2 — Clip Safe Algoritması

```
1. GPIO butonla CLIP_FLAG simüle et
2. Algoritmayı tetikle

□ Tepki süresi (GPIO'dan SPI komutuna): ≤ 5ms ✅
□ Her tetiklemede −2dB düşürme: ✅
□ 10 ardışık tetiklemede stabil: ✅
□ Kayıt durduktan 5sn sonra eski kazanca dönüş: ✅
```

---

## FAZ 1.5 — GO/NO-GO KARAR TABLOSU

**Tüm kollar tamamlandıktan sonra değerlendir:**

| Kol | Test | Geçme Kriteri | Sonuç |
|-----|------|--------------|-------|
| Sim | THAT1512 kazanç | ±0.5dB formül uyumu | ⬜ |
| Sim | Phantom soft-start | < 1.2sn, < +52V peak | ⬜ |
| Sim | OPA1688 THD | < 0.001% simüle | ⬜ |
| Fw | UAC2 enumerate | Win + macOS + Linux | ⬜ |
| Fw | I2S ses alımı | Kayıt çalışıyor | ⬜ |
| Fw | Latency @ 96kHz | ≤ 4ms | ⬜ |
| Bb | THAT1512 çalışıyor | Ses geçiyor, DC < 50mV | ⬜ |
| Bb | Kazanç kontrolü | 10–65dB erişilebilir | ⬜ |
| Bb | THD+N konsept | ≤ 0.05% (breadboard) | ⬜ |
| Alg | Auto Gain | 10sn kilitleme | ⬜ |
| Alg | Clip Safe | ≤ 5ms tepki | ⬜ |

```
KARAR:
□ Tüm testler geçti         → PCB Rev A SİPARİŞ VER ✅
□ 1–2 küçük sorun           → Düzelt (< 1 hafta) → Sipariş ver ⚠️
□ Kritik tasarım hatası     → Revize et → Faz 1.5 tekrarla ❌
```

---

## ÇIKTI LİSTESİ (PCB Siparişi Öncesi)

```
□ LTSpice sim. raporu (PDF)
□ XMOS firmware v0.1 (Git repo, çalışır halde)
□ Breadboard test raporu (ölçüm değerleri)
□ Algoritma test raporu (Auto Gain + Clip Safe)
□ Faz 1.5 Go/No-Go kararı (PM imzalı)
□ PCB Rev A BOM güncellemesi (sim'den gelen değişiklikler varsa)
```

---

## REVİZE PROJE TAKVİMİ

```
AY 1–3   : Faz 1   — Araştırma & Tasarım      ✅
AY 3–4   : FAZ 1.5 — Pre-PCB Doğrulama        ← YENİ (4–5 hafta)
AY 4–7   : Faz 2   — PCB Rev A + Prototip
AY 8–10  : Faz 3   — Alpha Doğrulama (Rev B)
AY 11–13 : Faz 4   — Beta & CE/FCC
AY 14    : Faz 5   — Üretim & Lansman

Toplam süre: 14 ay (değişmedi — Faz 1 sonuna paralel başlıyor)
```
