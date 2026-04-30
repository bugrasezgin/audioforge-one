# ⚡ AudioForge ONE — Faz 2: Prototip Geliştirme
**Kapsam:** Analog Devre Şeması + PCB Rev A + Firmware v0.1 + Mekanik Prototip  
**Süre:** Ay 4–7  
**Tarih:** 2026-04-28

---

## BÖLÜM 1 — Analog Devre Şeması

### 1.1 XLR/TRS Combo Giriş Devresi (Kanal 1)

```
XLR Pin 2 (HOT)  ──┬──[10Ω]──┬──────────────────────────────────► THAT1512 IN+
                   │          │
                  [C1]      [D1,D2]  ← Diyot köprüsü (1N4004 ×4)
                  22µF        │      ← Phantom +48V spike koruması
                   │          │
XLR Pin 3 (COLD) ──┴──[10Ω]──┴──────────────────────────────────► THAT1512 IN-

XLR Pin 1 (GND)  ────────────────────────────────────────────────► CHASSIS GND

Phantom Power (+48V):
+48V ──[6.81kΩ ±0.1%]──► XLR Pin 2    (eşleştirilmiş çift — CMRR için kritik)
+48V ──[6.81kΩ ±0.1%]──► XLR Pin 3

Phantom Switch (P-MOSFET + soft-start RC):
48V_CTRL ──► GATE of PMOS ──► 6.81kΩ çifti
Soft-start: RC = 10kΩ × 100µF → ~1 saniye yükseline süresi (tump-free)
```

**Kritik komponent notları:**
- **Diyot köprüsü:** 1N4004 (Schottky DEĞİL — kaçak akım gürültüsünü önle)
- **Seri dirençler:** Metal film, ±1% tolerans
- **Phantom resistorlar:** 6.81kΩ, ±0.1% eşleşme (CMRR doğrudan etkileniyor)
- **Kapasitörler:** 22µF / 100V, düşük ESR elektrolitik

---

### 1.2 Hi-Z Enstrüman Giriş Devresi (Kanal 2)

```
Jack (tip) ──────────────[JFET Buffer]──────────────────────► THAT1512 IN+
                          2SK170 / LSK170
                          Giriş empedansı: ≥ 1MΩ
                          Çıkış empedansı: ~600Ω

Jack (ring/sleeve) ──────────────────────────────────────────► THAT1512 IN- / GND
```

**Not:** JFET buffer, telli enstrümanların pickup empedansını korur. Direkt opamp girişi yeterli gürültüsüzlük sağlamaz.

---

### 1.3 THAT1512 Preamp & Auto Gain Devresi

```
                    ┌────────────────────────────────┐
  IN+ ─────────────►│                                │
                    │         THAT1512               ├────► OUT+ (preamp çıkış)
  IN- ─────────────►│                                │
                    │   Kazanç = 60dB + 20log(5kΩ/Rg)├────► OUT-
                    └──────────┬─────────────────────┘
                               │
                        GAIN PIN (Rg)
                               │
                    ┌──────────▼──────────────┐
                    │   MCP4131 Dijital Pot   │  ← SPI bus (STM32G071'den)
                    │   128 adım, 5kΩ         │
                    │   Kazanç aralığı:        │
                    │   10 dB (Rg=5kΩ)        │
                    │   65 dB (Rg=~15Ω)       │
                    └─────────────────────────┘
                    
Kazanç Formülü (THAT1512):
  G(dB) = 60 + 20 × log10(5000 / Rg)
  Rg = 5kΩ / 10^((G-60)/20)
  
  Örnek:
  G=10dB → Rg = 5kΩ / 10^(-50/20) = 5kΩ / 0.00316 ≈ 1.58MΩ  → Sınır
  G=40dB → Rg = 5kΩ / 10^(-20/20) = 5kΩ / 0.1 = 50kΩ
  G=60dB → Rg = 5kΩ / 10^(0) = 5kΩ
  G=65dB → Rg ≈ 2.8kΩ (MCP4131'in alt sınırı)
```

---

### 1.4 Clip Safe Detect Devresi

```
THAT1512 OUT+ ──┬────────────────────────────────────────────► ESS ADC
                │
                ├──[Diode Clamp + Comparator]
                │   LM393 Komparatör
                │   Referans: 0dBFS - 3dB = %70.7 × Vmax
                │
                └──► CLIP_FLAG ──► STM32G071 GPIO (Interrupt)

Clip Safe Algoritması (STM32G071):
1. CLIP_FLAG interrupt geldi
2. Mevcut Rg değerini kaydet (snapshot)
3. Rg'yi %6 artır (gain düşür, örn. -2dB)  
4. 100ms bekle
5. Eğer CLIP_FLAG hâlâ aktifse → tekrar %6 düşür
6. Kayıt tamamlandığında (USB STOP) → snapshot'tan geri yükle
```

---

### 1.5 Auto Gain Algoritması

```
Auto Gain Akışı (USB START → 10 saniye sürer):
┌─────────────────────────────────────────────┐
│ 1. Başlangıç kazancı: 40 dB (orta nokta)    │
│ 2. 500ms RMS ölçüm (ADC veri akışı)         │
│ 3. Hedef: -18 dBFS ± 3 dB                   │
│ 4. Ölçüm < -21 dBFS → Kazanç +3 dB         │
│    Ölçüm > -15 dBFS → Kazanç -3 dB         │
│    Ölçüm OK → Sabitle                       │
│ 5. 3 ardışık OK ölçüm → "Kilitlendi"         │
│ 6. LED halkası: Yeşil animasyon             │
│ 7. Kullanıcı knob'u çevirirse: Manuel mod   │
└─────────────────────────────────────────────┘
```

---

### 1.6 Analog Direct Monitor Bypass Devresi

```
THAT1512 OUT ──► [Analog Miks Matrisi]──────────────────────► HP1 Amp
                  (pasif resistor mix)
USB DAC OUT  ──►  Direct Mon Switch  ──────────────────────► HP2 Amp
                  (3-pos rotary SW)                         ► Monitor Out
                  
 Pozisyon 1 (OFF): Sadece DAC çıkışı → kulaklık
 Pozisyon 2 (MONO): Preamp mono + DAC stereo → kulaklık
 Pozisyon 3 (STEREO): Preamp stereo (L+R aynı) + DAC → kulaklık

Gecikme: 0ms (saf analog, dijital işlem YOK)
```

---

### 1.7 Kulaklık Amplifikatör Devresi

```
DAC OUT L/R ──[Volume Pot: Alps RK09]──► OPA1688 (HP1)
                                         • Çıkış: 150mW @ 32Ω
                                         • Çıkış: 50mW @ 250Ω
                                         • THD+N: 0.0001%
                                         
DAC OUT L/R ──[Volume Pot: Alps RK09]──► OPA1688 (HP2)  ← Bağımsız volume
                                         • Aynı spesifikasyonlar
                                         
Monitor Out ──[Main Volume Encoder]────► LME49600 Buffer
             (360° encoder, 100 adım)    • Balanced TRS çıkış
                                         • 20mW (yeterli line-level için)
```

---

### 1.8 +48V Phantom Power Üretimi

```
+5V USB ──► LM3478 (Boost Controller) ──► L1 (47µH) ──► D_Schottky ──┬──► +48V
                    │                                                   │
                    └────────────────────[Feedback: R1/R2 voltage div.]─┘
                    
Çıkış kapasitörü: 100µF / 63V
Mevcut kapasite: ~25mA (6.81kΩ × 2 ile 2 phantom mic besleme için yeterli: 48V/6.81kΩ = 7mA × 2 = 14mA)
Koruma: PTC sigorta 50mA
```

---

## BÖLÜM 2 — PCB Rev A Tasarım Kuralları

### 2.1 Katman Yapısı (4-Layer Stackup)

```
┌─────────────────────────────────────────────────────┐
│ LAYER 1 (TOP):    Bileşenler + yüksek hızlı sinyaller│
│                   USB D+/D-, I2S, SPI clock          │
├─────────────────────────────────────────────────────┤
│ LAYER 2 (GND):    ████ TEK PARÇA GND PLANE ████      │
│                   Kesintisiz, split YOK              │
├─────────────────────────────────────────────────────┤
│ LAYER 3 (PWR):    Güç rayları (+3.3V, +5V, +48V)    │
│                   Ferrit bead ile analog/dijital ayrımı│
├─────────────────────────────────────────────────────┤
│ LAYER 4 (BOTTOM): Analog sinyal izleri (ses yolu)    │
│                   Düşük hızlı sinyaller              │
└─────────────────────────────────────────────────────┘
```

**Neden split ground KULLANMIYORUZ?**
> Tek parça ground plane, USB yüksek frekans dönüş yolunun kısalmasını sağlar. Split kullanılırsa USB gürültüsü analog bölgeye köprülenebilir. Fiziksel bölümleme (floorplan) split'ten daha etkili.

---

### 2.2 PCB Floorplan

```
┌──────────────────────────────────────────────────────────────┐
│                       PCB TOP VIEW (150mm × 100mm)           │
│  ┌──────────┐  ┌──────────────────┐  ┌────────────────────┐  │
│  │ GÜÇ      │  │  DİJİTAL BÖLGE   │  │  ANALOG BÖLGE      │  │
│  │ YÖNETİMİ │  │  XMOS XU316      │  │  THAT1512          │  │
│  │ +48V     │  │  STM32G071       │  │  JFET Buffer       │  │
│  │ +12V     │  │  ESS ADC/DAC     │  │  Phantom koruma    │  │
│  │ +3.3V    │  │  MCP4131         │  │  OPA1688 ×2        │  │
│  └──────────┘  └──────────────────┘  └────────────────────┘  │
│                        ↑ Ferrit bead sınırı ↑                │
│  [USB-C]  [Analog Out ×3]  [XLR+TRS]  [Hi-Z]  [DC Jack]     │
└──────────────────────────────────────────────────────────────┘
```

---

### 2.3 Kritik Yönlendirme Kuralları

| Kural | Detay |
|-------|-------|
| USB D+/D- diferansiyel çift | 90Ω diferansiyel empedans, uzunluk eşleşmesi ±0.1mm |
| I2S CLK / DATA | Paralel izler arasında 3W kuralı (boşluk ≥ 3× iz genişliği) |
| +48V izleri | Geniş iz (≥1.5mm), analog sinyal izlerinden uzak tutulacak |
| Analog ses izleri (Layer 4) | Mümkün en kısa, 90° köşe yok, 45° kullanılacak |
| Decoupling kapasitörler | Her IC güç pini yanına, 100nF + 10µF çift depo |
| Ground stitching via | Her katman geçişinde yanına GND via ekle |

---

### 2.4 EMC Önlemleri (CE Ön Hazırlık)

- USB-C girişinde: Common-mode choke (TDK ACM2012)
- +48V hattında: Ferrit bead (100Ω @ 100MHz)
- Gövde ile PCB GND bağlantısı: Tek noktadan (chassis starground)
- Tüm harici konnektör pinlerinde: TVS diyot koruma
- Kristal / osilatör: Guard ring + GND via çevresi

---

## BÖLÜM 3 — Firmware v0.1 Mimarisi (XMOS XU316)

### 3.1 xCORE Task Dağılımı

```
XMOS XU316 — 16 Logical Core
════════════════════════════════════════════════════

TILE 0:
├── Core 0-1: lib_xud (USB PHY + Data Transport)
├── Core 2-3: lib_xua (USB Audio Class 2.0)
│              • UAC2 enumeration
│              • Control endpoint handler
│              • Audio streaming (2 giriş + 2 çıkış)
└── Core 4:   Decoupler (USB ↔ Audio arası buffer)

TILE 1:
├── Core 5-6: lib_i2s (I2S Master)
│              • ADC: BCLK, LRCLK, SDATA_IN
│              • DAC: BCLK, LRCLK, SDATA_OUT
├── Core 7:   AudioHw (Codec Başlatma)
│              • I2C master → ES9822Pro init
│              • I2C master → ES9023P init
│              • Sample rate değişim handler
├── Core 8:   Control Task
│              • SPI master → MCP4131 gain control
│              • UART → STM32G071 haberleşme
│              • Clip Safe interrupt handler
└── Core 9:   (Yedek / Gelecek özellikler)
```

---

### 3.2 Firmware Başlatma Akışı

```c
// Kavramsal XMOS firmware ana akışı (lib_xua tabanlı)

void main() {
    // 1. Donanım başlatma
    AudioHwInit();           // I2C üzerinden ADC/DAC reset + config
    ConfigureMCLK();         // 24.576 MHz (48kHz ailesi) veya 22.5792 MHz (44.1kHz)
    
    // 2. SPI → MCP4131 başlangıç kazancı
    SetGain_dB(40);          // Başlangıç: 40 dB (orta nokta)
    
    // 3. Paralel task başlatma (par bloğu)
    par {
        XUD_Main(usb_ep_out, usb_ep_in);    // USB transport
        XUA_AudioHub(audio_ports);           // USB ↔ I2S köprü
        I2S_Master(i2s_ports, audio_cb);    // ADC/DAC I2S
        ControlTask(spi_ports, uart_ports); // Gain + Clip Safe
    }
}

// AudioHwConfig — Her sample rate değişiminde çağrılır
void AudioHwConfig(unsigned sample_rate) {
    // ESS ES9822Pro ADC register yazma (I2C 0x10)
    i2c_write(ADC_ADDR, REG_SAMPLE_RATE, sr_to_reg(sample_rate));
    i2c_write(ADC_ADDR, REG_FORMAT, I2S_24BIT);
    
    // ESS ES9023P DAC register yazma (I2C 0x48)  
    i2c_write(DAC_ADDR, REG_SAMPLE_RATE, sr_to_reg(sample_rate));
    i2c_write(DAC_ADDR, REG_FORMAT, I2S_24BIT);
}
```

---

### 3.3 Auto Gain & Clip Safe — STM32G071 Firmware

```c
// STM32G071 — Ana kontrol döngüsü

#define TARGET_RMS_DBFS    (-18.0f)   // Hedef seviye
#define CLIP_THRESHOLD     (-1.0f)    // Clip Safe tetiklenme eşiği
#define GAIN_STEP_DB       (3.0f)     // Auto Gain adım büyüklüğü
#define CLIP_REDUCE_DB     (2.0f)     // Clip Safe azaltma miktarı

volatile bool clip_flag = false;
float current_gain_db = 40.0f;
bool auto_gain_active = false;
bool manual_override = false;

// Clip Safe Interrupt Handler (EXTI)
void EXTI0_IRQHandler(void) {
    clip_flag = true;
    float new_gain = current_gain_db - CLIP_REDUCE_DB;
    SetGain_MCP4131(new_gain);   // Anında uygula
    current_gain_db = new_gain;
    LED_SetClipWarning();
}

// Auto Gain Task (100ms timer interrupt)
void AutoGainTask(void) {
    if (!auto_gain_active || manual_override) return;
    
    float rms_dbfs = GetRMS_FromXMOS();  // UART'tan RMS değeri al
    
    if (rms_dbfs < (TARGET_RMS_DBFS - 3.0f)) {
        current_gain_db += GAIN_STEP_DB;  // Sesi yükselt
    } else if (rms_dbfs > (TARGET_RMS_DBFS + 3.0f)) {
        current_gain_db -= GAIN_STEP_DB;  // Sesi düşür
    } else {
        lock_count++;
        if (lock_count >= 3) {
            LED_SetGainLocked();           // Yeşil animasyon
            auto_gain_active = false;      // Kilitlendi, dur
        }
        return;
    }
    
    current_gain_db = CLAMP(current_gain_db, 10.0f, 65.0f);
    SetGain_MCP4131(current_gain_db);
}

// Knob değişim handler (encoder interrupt)
void KnobChangedHandler(int delta) {
    manual_override = true;          // Auto Gain iptal
    auto_gain_active = false;
    current_gain_db += delta * 1.0f; // Her tık = 1 dB
    current_gain_db = CLAMP(current_gain_db, 10.0f, 65.0f);
    SetGain_MCP4131(current_gain_db);
    LED_ShowGainLevel(current_gain_db);
}
```

---

### 3.4 USB Sürücü Hedefleri (v0.1)

| Platform | Hedef | Notlar |
|----------|-------|--------|
| Windows 10/11 | WASAPI + WDM | UAC2 sürücüsüz (class-compliant) |
| Windows ASIO | ASIO4ALL uyumlu | İleride özel ASIO sürücüsü (v0.5) |
| macOS 12+ | Core Audio (sürücüsüz) | UAC2 native destek |
| Linux | snd-usb-audio (sürücüsüz) | Kernel 4.4+ |
| iOS | UAC2 uyumlu | Lightning/USB-C adaptör ile |

---

## BÖLÜM 4 — Mekanik Prototip

### 4.1 Gövde Tasarımı

```
ÖN PANEL (170mm × 50mm, anodize alüminyum, 3mm kalınlık)
┌────────────────────────────────────────────────────────────┐
│ [XLR/TRS] [Hi-Z]  [GAIN●]  [48V■] [AIR■] [SAFE■]  [●●●] │
│                             [AUTO■]                  METER │
│ ─────────────────────────────────────────────────────────  │
│ [HP1 ──────○]  [HP2 ──○]             [MONITOR ────────○]  │
│ [HP1 ⌀]        [HP2 ⌀]                                     │
└────────────────────────────────────────────────────────────┘

ARKA PANEL (170mm × 30mm, anodize alüminyum)
┌────────────────────────────────────────────────────────────┐
│ [USB-C ▣]  [DC 12V ○]  [MON L ⌀]  [MON R ⌀]              │
└────────────────────────────────────────────────────────────┘

ÜST KAPAK: 3mm anodize alüminyum, "AudioForge ONE" lazer gravür
ALT PANEL: 3mm alüminyum, kauçuk ayaklar (×4)
YAN PANELLER: Entegre ekstrüzyon (gövde ile tek parça)
```

### 4.2 Prototip Üretim Yöntemi

| Aşama | Yöntem | Süre | Maliyet (5 adet) |
|-------|--------|------|-----------------|
| PCB Rev A | JLCPCB 4-layer + SMT | 2–3 hafta | ~$200 |
| Gövde prototipi | 3D baskı (SLA resin) | 1 hafta | ~$80 |
| PCB Rev B | JLCPCB (düzeltmeli) | 2–3 hafta | ~$180 |
| Gövde Rev A (metal) | CNC alüminyum (Çin) | 4–5 hafta | ~$350 |

---

## BÖLÜM 5 — Faz 2 Zaman Çizelgesi

```
AY 4    ├─[Şema tamamla]─[PCB layout başla]──────────────────────►
AY 5    ├────────────────[PCB layout bitir]─[JLCPCB siparişi]────►
AY 6    ├──────────────────────────────────[PCB geldi]─[Montaj]──►
        │                                  [Firmware v0.1 başla]─►
AY 7    ├──────────────────────────────────────────[İlk güç testi]►
        │                                          [I2S çalışıyor]►
        │                                          [USB enum. OK] ►
        └──────────────────────────── [Faz 2 Milestone: SES VAR!]
```

### Faz 2 Başarı Kriterleri (Go/No-Go)
- [ ] USB enumeration: Windows/macOS cihaz tanıdı
- [ ] I2S bağlantısı: ADC ve DAC sinyali doğrulandı
- [ ] Preamp: Giriş sinyali ADC'ye ulaşıyor (osciloskop)
- [ ] +48V phantom: Ölçüm 48V ±2V
- [ ] Kulaklık: HP1 çıkışında ses var
- [ ] Auto Gain: Algoritma gain'i ayarlıyor (LED feedback)
- [ ] Clip Safe: Aşırı sinyal durumunda gain düşüyor
