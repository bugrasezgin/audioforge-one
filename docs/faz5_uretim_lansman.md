# 🚀 AudioForge ONE — Faz 5: Üretim & Lansman
**Süre:** Ay 14 (4 Hafta)  
**Sorumlu:** PM + Tedarik Uzmanı + PO  
**Girdi:** PCB Rev C onaylı + CE/FCC sertifikalı + Beta onaylı  
**Çıktı:** Satışa hazır ürün — Türkiye & Doğu Avrupa pazarı

---

## BÖLÜM 1 — Pilot Seri Üretim

### 1.1 Üretim Planı

| Parametre | Değer |
|-----------|-------|
| İlk üretim adedi | **500 birim** |
| Üretici | Shenzhen ODM fabrika (PCBWay assembly veya yerel ODM) |
| PCB üretim | JLCPCB (4-layer, ENIG, PCB Rev C) |
| Gövde | CNC anodize alüminyum, Shenzhen tedarikçi |
| Montaj | SMT + el montajı (konnektörler, knob'lar) |
| Tahmini üretim süresi | **5–6 hafta** (sipariş → hazır ürün) |

---

### 1.2 Üretim Siparişi Kontrol Listesi

```
Fabrikaya verilecek dosyalar:
□ PCB Gerber dosyaları (Rev C)
□ BOM listesi (tam, tedarikçi parça numaraları ile)
□ Assembly drawing (bileşen yerleşim diyagramı)
□ Mekanik gövde CAD dosyası (STEP + DWG)
□ Panel baskı (silk screen) dosyası
□ Etiket tasarımı (alt panel — CE/FCC logoları dahil)
□ Ambalaj tasarımı & baskı dosyası
□ Renk numunesı: Anodize siyah (RAL 9017 yakın)

Fabrikadan alınacak:
□ Üretim başlamadan önce: 3 adet "golden sample" onayı
□ Üretim sırasında: %10 IQC (Incoming Quality Control) raporu
□ Üretim sonunda: T1 QC raporu (500 birimin tamamı)
```

---

### 1.3 Fabrika QC Uygulaması (T1 Prosedürü)

```
Üretim hattı QC akışı:

[SMT Montaj] → [AOI Tarama] → [El montajı] → [T1 Test]
                 (Optik kontrol)  (Konnektör,   (Voltaj +
                                   knob, gövde)   USB + Ses)

T1 Hedefleri:
□ AOI geçme oranı: ≥ %99
□ T1 fonksiyon geçme oranı: ≥ %98
□ Final paketleme geçme: %100

Başarısız birimler:
├── Hata kodu V-ERR → PCB katmanı sorunları → ayrıştır
├── Hata kodu USB-ERR → Firmware yeniden flash → tekrar test
└── Hata kodu AUD-ERR → Analog bölge kontrolü → tamir veya hurda
```

---

## BÖLÜM 2 — Lojistik & Gümrük (Çin → Türkiye)

### 2.1 Kargo Planı

| Seçenek | Süre | Maliyet (500 birim) | Risk |
|---------|------|---------------------|------|
| **Hava kargo (DHL/FedEx)** | 5–7 gün | ~$1,800–2,500 | Düşük |
| Deniz + hava kombine | 20–25 gün | ~$900–1,200 | Orta |
| Deniz kargo (tam konteyner) | 35–45 gün | ~$600–800 | Yüksek (gecikme) |

**Öneri:** İlk 500 birim için **hava kargo** (hız ve esneklik kritik, lansman gecikmemeli)

---

### 2.2 Türkiye Gümrük Süreci

```
HS Kodu: 8543.20 (Ses amplifikatörleri — ses kartları bu sınıfa girer)

Vergi & Masraflar:
┌──────────────────────────────┬────────────────────────────┐
│ Kalem                        │ Oran / Tutar               │
├──────────────────────────────┼────────────────────────────┤
│ Gümrük vergisi               │ %0 (AB-Türkiye GB anlaşması│
│                              │ kapsamında muaf olabilir)  │
│ KDV                          │ %20                        │
│ Özel Tüketim Vergisi (ÖTV)   │ %0 (elektronik alet)      │
│ Gümrük müşaviri ücreti       │ ~500–800 TL/sevkiyat       │
│ Depo / antrepo               │ ~200–400 TL/gün            │
└──────────────────────────────┴────────────────────────────┘

Gerekli belgeler:
□ Proforma fatura (invoice)
□ Packing list
□ Menşe şahadetnamesi (Certificate of Origin — Çin)
□ CE Uygunluk Beyanı (DoC)
□ Taşıma belgesi (AWB - Air Waybill)
□ MSDS (malzeme güvenlik belgesi — lityum pil yok, basit)
```

---

### 2.3 Depo & Envanter

```
İlk aşama depolama (500 birim):
├── Seçenek A: 3PL (Third Party Logistics) İstanbul
│   Maliyet: ~3,000–5,000 TL/ay
│   Avantaj: Sipariş yönetimi, kargo entegrasyonu
│
└── Seçenek B: Distribütör deposu (Dore Müzik vb.)
    Maliyet: Konsinye anlaşmayla $0 depo masrafı
    Avantaj: Satıcı kendi stoğunu yönetir

Stok eşikleri:
□ Stok < 100 birim → Yeni üretim siparişi tetikle
□ Stok < 50 birim → Acil tedarik planı devreye gir
```

---

## BÖLÜM 3 — Türkiye Lansman Stratejisi

### 3.1 Fiyatlandırma

| Kanal | Fiyat (TL) | Fiyat (USD) | Not |
|-------|-----------|-------------|-----|
| **D2C (audioforge.com.tr)** | **5.490 TL** | ~$144 | En ucuz, %20 marj avantajı |
| Müzik mağazası | 5.990 TL | ~$158 | Standart perakende |
| Online (Trendyol/Hepsiburada) | 5.690 TL | ~$150 | Platform komisyonu dahil |
| Stüdyo paketi (mic+kulaklık) | 9.990 TL | ~$263 | Bundle — daha yüksek marj |

**Scarlett Solo rakip fiyatı:** 8.700–9.500 TL → Bizim fiyatımız **%35–42 daha ucuz**

---

### 3.2 Lansman Takvimi (Ay 14)

```
HAFTA 1 — Sessiz Ön Lansman
├── Ürünü 50 öncü kullanıcıya (beta testers) indirimli sun (%20 off)
├── İlk kullanıcı fotoğrafları & video: Sosyal medya içeriği
└── audioforge.com.tr ön kayıt sayfası aktif

HAFTA 2 — Basın & Influencer
├── Türk müzik YouTube kanallarına demo birimi gönder:
│   (Örn: müzik ekipman inceleme kanalları)
├── Müzik dergileri/blogları için basın açıklaması
└── İlk inceleme videoları yayınlanır

HAFTA 3 — Resmi Lansman
├── audioforge.com.tr satış başlangıcı
├── Trendyol & Hepsiburada mağaza açılışı
├── Dore Müzik & ortaklardaki rafta
└── Instagram/TikTok: "Unboxing & First Sound" içerik dalgası

HAFTA 4 — Büyütme
├── Google Ads: "Ses kartı", "USB ses kartı", "mikrofon ses kartı"
├── YouTube pre-roll: Müzik prodüksiyon kanalları
└── İlk satış verilerini analiz et → Fiyat/kanal ayarlaması
```

---

### 3.3 Pazarlama İçerik Planı

| İçerik | Platform | Hedef |
|--------|----------|-------|
| "Scarlett Solo vs AudioForge ONE" karşılaştırma | YouTube | Arama trafiği — en yüksek dönüşüm |
| "Auto Gain nasıl çalışır?" demo | TikTok + Reels | Gen Z içerik üreticiler |
| "Türk yapımı ses kartı" hikaye | Instagram | Marka farkındalığı |
| Kurulum videosu (3 dak.) | YouTube + Web | Alıcı güveni |
| Podcaster setup rehberi | Blog + YouTube | Podcaster segment |

---

### 3.4 Satış Kanalı Hedefleri (İlk 3 Ay)

| Kanal | Hedef Satış | Gelir (TL) |
|-------|------------|-----------|
| D2C (web) | 120 birim | 658,800 TL |
| Müzik mağazaları | 180 birim | 1,078,200 TL |
| Online platform | 100 birim | 569,000 TL |
| Stüdyo paket | 60 set | 599,400 TL |
| **Toplam (3 ay)** | **460 birim** | **~2,905,400 TL** |

---

## BÖLÜM 4 — Garanti & Teknik Destek

### 4.1 Garanti Politikası

| Konu | Kural |
|------|-------|
| Garanti süresi | **2 yıl** (AB CE direktifi minimum 1 yıl — biz 2 yıl ile öne çıkıyoruz) |
| Garanti kapsamı | Üretim hatası, elektronik arıza |
| Garanti dışı | Fiziksel hasar, sıvı teması, yanlış kullanım |
| İade süresi | 14 gün (e-ticaret yönetmeliği zorunluluğu) |
| RMA süreci | Web form → kargo etiketi → tamir/değişim → 10 iş günü |

---

### 4.2 Teknik Destek Yapısı

```
Seviye 1 — Self-service:
└── Web sitesi: SSS, kurulum kılavuzu, video
└── Companion App: Dahili "Yardım" bölümü
└── E-posta: 48 saat yanıt garantisi

Seviye 2 — İnsan desteği:
└── WhatsApp destek hattı (09:00–18:00, hafta içi)
└── Firmware uzaktan güncelleme (OTA)

Seviye 3 — Tamir:
└── İstanbul servis noktası (anlaşmalı elektronik servis)
└── Ücretsiz kargo (garanti kapsamında)
```

---

## BÖLÜM 5 — TAM FİNANSAL ÖZET

### 5.1 Proje Toplam Maliyeti (14 Ay)

| Faz | Kalem | Maliyet |
|-----|-------|---------|
| Faz 1–1.5 | Araştırma + Eval ekipmanlar | ~$4,500 |
| Faz 2 | PCB Rev A + Rev B (5+5 birim) | ~$400 |
| Faz 3 | Test ekipmanı (QA403) | ~$450 |
| Faz 4 | CE/FCC + Beta birimleri + App + Ambalaj | ~$12,100 |
| Faz 5 | 500 birim üretim (BOM ~$62 × 500) | ~$31,000 |
| Faz 5 | Hava kargo Çin → İstanbul | ~$2,200 |
| Faz 5 | Gümrük + lojistik | ~$1,500 |
| Faz 5 | Pazarlama (lansman) | ~$3,000 |
| **TOPLAM PROJE MALİYETİ** | | **~$55,150** |

> **Ekip maliyeti dahil değil** (8 kişi × 14 ay = şirket iç kaynak veya serbest çalışan)

---

### 5.2 Gelir & Kâr Projeksiyonu

| Senaryo | Birim | Satış Fiyatı | Brüt Gelir | Brüt Kâr |
|---------|-------|-------------|-----------|---------|
| 500 birim satış | 500 | $155 ort. | $77,500 | ~$46,500 |
| 1000 birim (6 ay) | 1000 | $155 ort. | $155,000 | ~$101,000 |
| 2000 birim (1 yıl) | 2000 | $150 ort. | $300,000 | ~$208,000 |

**Başa baş noktası:** ~360 birim satış (tüm proje maliyeti karşılanır)

---

### 5.3 Faz 5 Go/No-Go (Lansman Kararı)

| Kriter | Durum |
|--------|-------|
| CE sertifikası alındı | ⬜ |
| 500 birim T1 QC geçti (≥%98) | ⬜ |
| Companion App App Store/web'de yayında | ⬜ |
| En az 2 distribütör anlaşması imzalı | ⬜ |
| Web sitesi satışa hazır | ⬜ |
| İlk 5 influencer içeriği hazır | ⬜ |

---

## BÖLÜM 6 — AudioForge DUO'ya Geçiş

### Tetikleyici Koşullar

```
Aşağıdakilerden biri gerçekleştiğinde DUO geliştirmesi başlar:

□ AudioForge ONE 1,000 birim satışa ulaştı     → Pazar güveni kanıtlandı
□ Beta kullanıcılarından "2 giriş istiyoruz"   → Talep doğrulandı
□ ONE üretim hattı stabil (3+ ay sorunsuz)     → Altyapı hazır
□ Avrupa distribütör görüşmeleri başladı       → Pazar hazır

DUO için ONE'dan aktarılacak teknoloji:
├── XMOS XU316 firmware (temel UAC2 kodu)
├── THAT1512 analog devre (2. preamp eklenir)
├── Companion App (UI genişletilir)
├── Alüminyum gövde tasarım dili
└── CE/FCC teknik dosyası (güncellenerek)

DUO ek geliştirme süresi: ~8 ay (ONE'dan bağımsız 18 ay değil)
```

---

## PROJE ÖZET TABLOSU (Tüm Fazlar)

```
FAZ      SÜRE        ÇIKTI                          DURUM
─────────────────────────────────────────────────────────
Faz 1    Ay 1–3      Teknik spec + mimari + BOM       ✅ Tamamlandı
Faz 1.5  Ay 3–4      Pre-PCB doğrulama ($345)         ⬜ Planlandı
Faz 2    Ay 4–7      PCB Rev A + Firmware v0.1        ⬜ Planlandı
Faz 3    Ay 8–10     Alpha ölçümler + PCB Rev B       ⬜ Planlandı
Faz 4    Ay 11–13    CE/FCC + Beta + App v1.0         ⬜ Planlandı
Faz 5    Ay 14       500 birim üretim + Lansman        ⬜ Planlandı
─────────────────────────────────────────────────────────
TOPLAM   14 Ay       Pazarda ürün                     🎯 HEDEF
```
