# AudioForge ONE — USB-C Audio Interface

> **Profesyonel kalitede, rekabetçi fiyatlı USB-C ses kartı**  
> Focusrite Scarlett Solo Gen 4 rakibi | Türkiye & Doğu Avrupa pazarı

---

## Proje Özeti

| Parametre | Değer |
|-----------|-------|
| Hedef ürün | AudioForge ONE (1 giriş, 2 çıkış) |
| Rakip | Focusrite Scarlett Solo Gen 4 |
| Hedef fiyat | ~5.490 TL (%35–42 daha ucuz) |
| Üretim modeli | Çin ODM (JLCPCB) + Türkiye distribüsyon |
| Toplam süre | 14 ay |
| İlk üretim | 500 birim pilot seri |

## Teknik Özellikler

| Parametre | Hedef |
|-----------|-------|
| EIN | ≤ −131 dBu |
| THD+N | ≤ 0.0015% |
| Dinamik Aralık | ≥ 120 dB |
| Latency | ≤ 4ms @ 96kHz / 64 sample |
| Örnekleme | 44.1 / 48 / 96 / 192 kHz |
| USB | USB-C, UAC2 (sürücüsüz) |
| Phantom | +48V |
| Özel özellikler | Auto Gain, Clip Safe, Direct Monitor |

## Ana Bileşenler

| Bileşen | Model | Görev |
|---------|-------|-------|
| Preamp | THAT1512 | Düşük gürültülü mikrofon ön amplifikatör |
| ADC | ESS ES9822Pro | 32-bit, 120dB DNR |
| DAC | ESS ES9023P | 24-bit, 112dB DNR |
| USB Controller | XMOS XU316 | USB Audio Class 2.0 |
| MCU | STM32G071 | Auto Gain & Clip Safe kontrolü |
| Dijital Pot | MCP4131 | SPI kazanç kontrolü |
| HP Amp | TI OPA1688 | 150mW @ 32Ω kulaklık çıkışı |

## Proje Yapısı

```
audioforge-one/
├── docs/                    # Proje belgeleri
│   ├── implementation_plan.md
│   ├── teknik_spesifikasyon.md
│   ├── mimari_ve_bilesen_secimi.md
│   ├── pazar_analizi_karar.md
│   ├── faz1_5_pre_pcb.md
│   ├── faz2_prototip.md
│   ├── faz3_alpha_dogrulama.md
│   ├── faz4_beta_uyumluluk.md
│   ├── faz5_uretim_lansman.md
│   └── test_proseduru.md
├── simulation/              # Analog devre simülasyonları
│   ├── analog_simulation.py # Faz 1.5 Kol 1 — Python simülasyonu
│   └── audioforge_analog_sim.png
├── firmware/                # XMOS & STM32 firmware (yakında)
├── hardware/                # KiCad şema & PCB (yakında)
└── README.md
```

## Geliştirme Fazları

| Faz | Süre | Durum |
|-----|------|-------|
| Faz 1 — Araştırma & Tasarım | Ay 1–3 | ✅ Tamamlandı |
| Faz 1.5 — Pre-PCB Doğrulama | Ay 3–4 | 🔄 Devam ediyor |
| Faz 2 — PCB Rev A + Firmware | Ay 4–7 | ⬜ Planlandı |
| Faz 3 — Alpha Doğrulama | Ay 8–10 | ⬜ Planlandı |
| Faz 4 — Beta & CE/FCC | Ay 11–13 | ⬜ Planlandı |
| Faz 5 — Üretim & Lansman | Ay 14 | ⬜ Planlandı |

## Simülasyon Sonuçları (Faz 1.5 Kol 1)

> Gerçek donanım olmadan Python ile matematiksel simülasyon

- THAT1512 + MCP4131: 128 adım, 10–65 dB kazanç aralığı ✅
- EIN @ G=60dB: −129.4 dBu (revizyon gerekiyor — hedef −131)
- Phantom soft-start: RC değeri düzeltilecek (3.3kΩ + 100µF)
- OPA1688: 2066 mW @ 32Ω — hedefin üzerinde ✅

## Kurulum (Simülasyon)

```bash
git clone https://github.com/KULLANICI_ADI/audioforge-one.git
cd audioforge-one
python -m pip install numpy matplotlib
python simulation/analog_simulation.py
```

---

*Bu proje AI destekli mühendislik metodolojisi ile geliştirilmektedir.*  
*Proje Yöneticisi: [İsim] | Teknik Ekip: AI (Antigravity)*
