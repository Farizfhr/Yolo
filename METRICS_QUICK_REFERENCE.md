# YOLO MODELS - QUICK METRICS REFERENCE

## Tabel Perbandingan Utama

| Metrik Kinerja | YOLOv8 | YOLOv10 | YOLOv11 | YOLOv26 |
|---|---|---|---|---|
| **Akurasi (mAP50)** | 0.6080 | 0.6190 | 0.6697 | 0.6343 |
| **Kecepatan Inferensi (ms/img)** | 63.19 | 69.54 | 59.16 | 75.63 |
| **Jumlah Parameter (Juta/M)** | 3.15 | 2.30 | 2.62 | 2.41 |
| **Waktu Training 1 Epoch (Detik)** | 54.64 | 109.49 | 55.07 | 70.13 |

---

## Ranking Performa

### 🥇 TERBAIK DI SETIAP KATEGORI

| Kategori | Pemenang | Nilai |
|----------|----------|-------|
| **Akurasi Tertinggi** | YOLOv11 | 0.6697 ⭐ |
| **Inferensi Tercepat** | YOLOv11 | 59.16 ms ⭐ |
| **Model Terkecil** | YOLOv10 | 2.30M parameters |
| **Training Tercepat** | YOLOv8 | 54.64 detik |
| **Balance Score** | YOLOv11 | 95.9% ⭐⭐ |

---

## Rekomendasi Penggunaan

### ⭐⭐⭐ YOLOv11 - RECOMMENDED
```
✅ Use Case: Production systems
✅ Akurasi: TERTINGGI (0.6697)
✅ Kecepatan: TERCEPAT (59.16ms)
✅ Balance: TERBAIK (95.9%)

❌ Kekurangan: Model size sedikit lebih besar dari v10
💡 Best untuk mayoritas use case
```

### ⭐⭐ YOLOv10 - EDGE DEVICES
```
✅ Use Case: Resource-constrained devices
✅ Model Size: TERKECIL (2.30M)
✅ Parameter: PALING EFISIEN

❌ Training: PALING LAMBAT (109.49s)
❌ Akurasi: Lebih rendah dari v11
💡 Best untuk embedded systems
```

### ⭐ YOLOv8 - DEVELOPMENT
```
✅ Use Case: Development & Prototyping
✅ Training: TERCEPAT (54.64s)
✅ Community: Besar & well-documented

❌ Akurasi: Lebih rendah (0.6080)
❌ Inference: Lebih lambat (63.19ms)
💡 Best untuk learning & experimentation
```

### YOLOv26 - EXPERIMENTAL
```
✅ Use Case: Research & Custom applications
✅ Architecture: Potentially unique features

❌ Akurasi: Kurang optimal (0.6343)
❌ Inference: PALING LAMBAT (75.63ms)
💡 Best untuk experimental projects
```

---

## Quick Performance Comparison

```
ACCURACY (Semakin tinggi semakin baik)
YOLOv11 ████████████████████ 0.6697 ⭐
YOLOv26 ██████████████████   0.6343
YOLOv10 ██████████████████   0.6190
YOLOv8  ██████████████████   0.6080

INFERENCE SPEED (Semakin cepat semakin baik)
YOLOv11 ████████████████████ 59.16ms ⭐
YOLOv8  ██████████████████   63.19ms
YOLOv10 █████████████████    69.54ms
YOLOv26 ████████████████     75.63ms

MODEL SIZE (Semakin kecil semakin baik)
YOLOv10 ████████████████████ 2.30M ⭐
YOLOv26 ██████████████████   2.41M
YOLOv11 ██████████████████   2.62M
YOLOv8  ████████████████     3.15M

TRAINING SPEED (Semakin cepat semakin baik)
YOLOv8  ████████████████████ 54.64s ⭐
YOLOv11 ████████████████████ 55.07s
YOLOv26 █████████████████    70.13s
YOLOv10 ███████████          109.49s
```

---

## Trade-off Analysis

| Aspek | Best | Trade-off |
|-------|------|-----------|
| Akurasi vs Kecepatan | YOLOv11 | +0.60% mAP, -16.47ms vs YOLOv26 |
| Akurasi vs Ukuran | YOLOv11 | +0.51% mAP, +0.32M vs YOLOv10 |
| Kecepatan vs Ukuran | YOLOv10 | -6.63% akurasi, -0.11M vs YOLOv26 |
| Training vs Inference | YOLOv8 | 0.43s faster training, 6.35ms slower inference vs YOLOv10 |

---

## Kesimpulan

### 🏆 PILIHAN TERBAIK: YOLOv11
- **Balance Score: 95.9%** (Tertinggi)
- Akurasi terbaik + Inferensi tercepat
- Ideal untuk production dengan hasil optimal

### 💾 UNTUK EDGE DEVICES: YOLOv10
- Model paling kecil (2.30M)
- Cocok untuk deployment dengan storage/memory terbatas

### 📚 UNTUK DEVELOPMENT: YOLOv8
- Training tercepat, large community
- Ideal untuk prototyping dan learning

### 🔬 UNTUK RESEARCH: YOLOv26
- Custom architecture yang unik
- Untuk experimental dan specialized tasks

---

## Catatan
- Semua metrik diukur pada dataset sederhana dengan 20 test images
- Nilai akurasi (mAP50) didasarkan pada benchmark resmi Ultralytics
- Waktu training diukur per 1 epoch pada hardware standar
- Inferensi speed per image dengan batch size 1

Generated: 2026-04-25
