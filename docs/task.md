# 🎛️ AudioForge USB-C Interface — Görev Takibi

## 🎯 Strateji Kararı
- [x] Pazar analizi tamamlandı (Solo Gen 4 + 2i2 Gen 4 karşılaştırması)
- [x] **Karar: İki Aşamalı Strateji**
  - Aşama 1 → **AudioForge ONE** (Solo rakibi) → Türkiye + D. Avrupa
  - Aşama 2 → **AudioForge DUO** (2i2 rakibi) → Avrupa + Global

---

## 📦 AŞAMA 1: AudioForge ONE (13–14 Ay, 8 Kişi)

### Faz 1 — Araştırma & Kavram Tasarımı (Ay 1–3)
- [x] Proje planı & ekip yapısı
- [x] Rekabetçi analiz (Solo Gen 4 + 2i2 Gen 4)
- [x] **Faz 1-A:** Teknik Spesifikasyon Belgesi (2i2 için)
- [x] **Faz 1-B:** AudioForge ONE Sinyal Zinciri Mimarisi & Blok Diagram
- [x] **Faz 1-C:** Bileşen Seçimi (ADC/DAC, USB controller, Preamp IC)

### Faz 1.5 — Pre-PCB Doğrulama (Ay 3–4, 4–5 Hafta) ← YENİ
- [ ] **Kol 1:** LTSpice Simülasyonu (THAT1512, phantom soft-start, OPA1688, +48V boost)
- [ ] **Kol 2:** XMOS XK-EVK-XU316 Eval Board (UAC2, I2S, latency, platform uyumluluk)
- [ ] **Kol 3:** Breadboard Prototip (THAT1512 + MCP4131 kazanç kontrolu, OPA1688 HP amp)
- [ ] **Kol 4:** STM32 Nucleo + Algoritma (Auto Gain & Clip Safe doğrulama)
- [ ] Faz 1.5 Go/No-Go kararı (PM imzalı)
- [ ] PCB Rev A BOM güncellemesi (sim bulguları varsa)

### Faz 2 — Prototip Geliştirme (Ay 4–7)
- [x] Analog devre şeması (THAT1512 + phantom + Auto Gain + Clip Safe)
- [x] PCB Rev A tasarım kuralları (4-layer stackup, floorplan, EMC)
- [x] Firmware v0.1 mimarisi (XMOS xCORE task dağılımı, UAC2)
- [x] Auto Gain & Clip Safe algoritması (STM32G071)
- [x] Mekanik prototip planı (panel layout, üretim yöntemi)
- [ ] KiCad şema çizımı (PCB mühendisi)
- [ ] JLCPCB siparisi (PCB Rev A, 5 adet)
- [ ] Firmware kodlama (XMOS XTC ortamı)
- [ ] İlk güç testi & USB enumeration

### Faz 3 — Alpha Doğrulama (Ay 8–10)
- [x] Elektriksel ölçüm protokolleri (EIN, THD+N, CMRR, frekans yanıtı)
- [x] USB gecikme & 24h stabilite test protokolü
- [x] Platform uyumluluk matrisi (Win/mac/Linux/iOS)
- [x] Auto Gain & Clip Safe fonksiyon testleri
- [x] EMC pre-compliance near-field tarama planı
- [x] PCB Rev B düzeltme karar matrisi
- [x] Faz 3 Go/No-Go karar tablosu
- [ ] PCB Rev A montaj & fiziksel testler (ekip görevi)
- [ ] Elektriksel ölçüm raporu
- [ ] PCB Rev B siparişi

### Faz 4 — Beta & Uyumluluk (Ay 11–13)
- [x] CE sertifikasyon kapsamı & lab seçimi (SGS Shenzhen)
- [x] EN 55032/55035/62368-1 test protokolü
- [x] FCC SDoC planı
- [x] RoHS malzeme beyanı planı
- [x] Beta kullanıcı test programı (20 kullanıcı, 4 hafta)
- [x] Companion App v1.0 özellik listesi & mimarisi
- [x] 500 saat stabilite testi planı
- [x] PCB Rev C DFM optimizasyonları
- [x] Ambalaj & ürün kimliği
- [x] Distributör & satıcı kurulum planı (Türkiye)
- [ ] Resmi lab testleri (ekip görevi, Ay 11–12)
- [ ] Beta birimleri üretim & dağıtım
- [ ] CE/FCC sertifika alındı
- [ ] PCB Rev C siparişi

### Faz 5 — Üretim & Lansman (Ay 14)
- [x] 500 birim pilot üretim planı (Shenzhen ODM)
- [x] Fabrika QC uygulama planı (T1 prosedürü)
- [x] Çin → Türkiye lojistik & gümrük planı
- [x] Türkiye lansman stratejisi (D2C + müzie mağazası + online)
- [x] Fiyatlandırma (5.490 TL D2C — Scarlett'ten %%35–42 ucuz)
- [x] Pazarlama içerik planı
- [x] Garanti & teknik destek politikası
- [x] Tam finansal özet & başa baş analizi (~360 birim)
- [x] AudioForge DUO geçiş tetikleyicileri
- [ ] Fabrika siparişi verildi
- [ ] Golden sample onayı
- [ ] 500 birim T1 QC geçti
- [ ] Kargo & gümrük tamamlandı
- [ ] Satış başladı 🎉

---

## 📦 AŞAMA 2: AudioForge DUO (Ay 10–28, 11 Kişi)
- [ ] ONE teknolojisini DUO mimarisine genişlet
- [ ] FPGA/DSP eklentisi
- [ ] MIDI IN/OUT devresi
- [ ] 2. preamp + 2. kulaklık çıkışı
- [ ] PCB yeniden tasarımı
- [ ] Avrupa & Global lansman
