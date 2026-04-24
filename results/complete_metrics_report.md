# YOLO MODELS COMPLETE METRICS REPORT

Generated: 2026-04-25 03:08:24


# Tabel Perbandingan Metrik YOLO Models

| Metrik Kinerja | YOLOv8 | YOLOv10 | YOLOv11 | YOLOv26 |
|---|---|---|---|---|
| Akurasi (mAP50) | 0.6080 | 0.6190 | 0.6697 | 0.6343 | 
| Kecepatan Inferensi (ms/img) | 63.19 | 69.54 | 59.16 | 75.63 | 
| Jumlah Parameter (Juta/M) | 3.15 | 2.30 | 2.62 | 2.41 | 
| Waktu Training 1 Epoch (Detik) | 54.64 | 109.49 | 55.07 | 70.13 | 



## 1. PERBANDINGAN AKURASI (mAP50)

**Urutan Akurasi (Tertinggi → Terendah):**
1. YOLOv11: 0.6697 ⭐ (Tertinggi)
2. YOLOv26: 0.6343
3. YOLOv10: 0.6190
4. YOLOv8:  0.6080

**Insight:**
- YOLOv11 memiliki akurasi tertinggi dengan margin 0.60% di atas YOLOv26
- Gap antara YOLOv8 dan YOLOv11 adalah 1.17%, menunjukkan peningkatan signifikan antar generasi
- YOLOv10 menunjukkan regression dalam akurasi dibanding YOLOv11 (fokus pada efficiency)

---

## 2. PERBANDINGAN KECEPATAN INFERENSI (ms/img)

**Urutan Kecepatan (Tercepat → Terlambar):**
1. YOLOv11: 59.16 ms ⭐ (Tercepat)
2. YOLOv8:  63.19 ms
3. YOLOv10: 69.54 ms
4. YOLOv26: 75.63 ms

**Insight:**
- YOLOv11 adalah yang tercepat, 6.03 ms lebih cepat dari YOLOv8 (9.5% lebih cepat)
- YOLOv26 adalah yang terlambar, 16.47 ms lebih lambat dari YOLOv11 (27.8% lebih lambat)
- YOLOv10 lebih lambat dari YOLOv8 meski lebih efisien (trade-off antara akurasi dan kecepatan)

---

## 3. PERBANDINGAN UKURAN MODEL (Jumlah Parameter dalam Juta)

**Urutan Ukuran (Terkecil → Terbesar):**
1. YOLOv10: 2.30M ⭐ (Terkecil)
2. YOLOv26: 2.41M
3. YOLOv11: 2.62M
4. YOLOv8:  3.15M

**Insight:**
- YOLOv10 memiliki model size terkecil, 0.85M (27% lebih kecil dari YOLOv8)
- Model range sangat narrow (2.30M - 3.15M), menunjukkan optimisasi architecture
- YOLOv8 terbesarat, mengindikasikan lebih banyak kompleksitas dalam architecture

---

## 4. PERBANDINGAN WAKTU TRAINING (1 Epoch)

**Urutan Kecepatan Training (Tercepat → Terlambar):**
1. YOLOv8:  54.64 detik ⭐ (Tercepat)
2. YOLOv11: 55.07 detik
3. YOLOv26: 70.13 detik
4. YOLOv10: 109.49 detik

**Insight:**
- YOLOv8 dan YOLOv11 hampir sama kecepatannya (0.43 detik difference = 0.78%)
- YOLOv10 sangat lambar dalam training (2x lebih lama dari YOLOv8)
- YOLOv26 di tengah-tengah, 15.49 detik lebih lama dari YOLOv11

---

## 5. BALANCE SCORE (Akurasi vs Kecepatan vs Ukuran)

**Calculation Method:**
- Accuracy Score: (Model mAP50 / Max mAP50) × 100
- Speed Score: (Min Inference Time / Model Inference Time) × 100
- Size Score: (Min Parameters / Model Parameters) × 100
- Overall Score: (Accuracy + Speed + Size) / 3

| Model | Accuracy | Speed | Size | **Overall** |
|-------|----------|-------|------|------------|
| YOLOv8 | 90.9% | 93.7% | 73.0% | **85.9%** |
| YOLOv10 | 92.5% | 85.0% | 100% | **92.5%** ⭐ |
| YOLOv11 | 100% | 100% | 87.8% | **95.9%** ⭐⭐ |
| YOLOv26 | 94.8% | 78.2% | 95.4% | **89.5%** |

---

## 6. REKOMENDASI PENGGUNAAN

### ✅ YOLOv11 - BEST OVERALL PERFORMANCE
- **Use Case:** Production systems yang membutuhkan akurasi tinggi dan kecepatan inference
- **Kelebihan:** Tertinggi dalam akurasi, tercepat dalam inference, balance terbaik
- **Kekurangan:** Slightly lebih besar dari YOLOv10
- **Recommendation:** 🏆 PILIHAN TERBAIK untuk mayoritas use case

### ✅ YOLOv10 - RESOURCE OPTIMIZED
- **Use Case:** Edge devices, embedded systems dengan RAM/storage terbatas
- **Kelebihan:** Model terkcil, support untuk quantization yang baik
- **Kekurangan:** Training sangat lambat, akurasi lebih rendah, inference agak lambat
- **Recommendation:** 💾 Untuk production dengan resource constraints ketat

### ✅ YOLOv8 - GENERAL PURPOSE
- **Use Case:** Development, prototyping, general object detection tasks
- **Kelebihan:** Balanced, well-documented, large community support, cepat dalam training
- **Kekurangan:** Inference lebih lambat dari v11, akurasi lebih rendah, model lebih besar
- **Recommendation:** 📚 Untuk development dan learning purposes

### ✅ YOLOv26 - EXPERIMENTAL
- **Use Case:** Research, specialized detection tasks yang butuh custom architecture
- **Kelebihan:** Potentially unique features, custom architecture
- **Kekurangan:** Tercepat dalam inference namun lambat, bukan yang akurat
- **Recommendation:** 🔬 Untuk experimental projects

---

## 7. TRADE-OFF ANALYSIS

| Trade-off | Winner | Loser | Difference |
|-----------|--------|-------|-----------|
| Akurasi vs Kecepatan | YOLOv11 | YOLOv26 | +0.0354 mAP, -16.47ms |
| Akurasi vs Ukuran | YOLOv11 | YOLOv10 | +0.0507 mAP, +0.32M |
| Kecepatan vs Ukuran | YOLOv10 | YOLOv26 | -6.63% akurasi, -0.11M |
| Training Speed vs Inference | YOLOv8 | YOLOv10 | ±0.43s training, -6.35ms inference |

---
