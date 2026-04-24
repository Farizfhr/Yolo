# YOLO Models Comparison Project

Proyek ini melakukan perbandingan komprehensif antara berbagai versi YOLO (YOLOv8, YOLOv10, YOLOv11, YOLOv26) untuk object detection pada dataset sederhana.

## 📋 Struktur Proyek

```
yolo/
├── 1_setup_requirements.py       # Install framework & dependencies
├── 2_download_sample_images.py   # Download/create test images
├── 3_yolo_comparison.py          # Main comparison script
├── 4_analysis_report.py          # Generate detailed analysis report
├── run_all.py                    # Script untuk menjalankan semua steps
├── README.md                     # Dokumentasi ini
│
├── data/                         # Folder untuk dataset
├── images_test/                  # Folder untuk 20 test images
└── results/                      # Hasil inference dan analisis
    ├── YOLOv8/                  # Results from YOLOv8
    ├── YOLOv10/                 # Results from YOLOv10
    ├── YOLOv11/                 # Results from YOLOv11
    ├── comparison_results.json   # Metrics perbandingan
    ├── comparison_visualization.png # Chart perbandingan
    └── analysis_report.md        # Laporan analisis lengkap
```

## 🚀 Quick Start

### Option 1: Automated Execution
```bash
python run_all.py
```

### Option 2: Step-by-step Execution
```bash
# Step 1: Setup requirements
python 1_setup_requirements.py

# Step 2: Prepare test images
python 2_download_sample_images.py

# Step 3: Run YOLO comparison
python 3_yolo_comparison.py

# Step 4: Generate analysis report
python 4_analysis_report.py
```

## 📋 Requirements

- Python 3.8 atau lebih tinggi
- GPU (opsional, akan jalan di CPU juga)
- RAM minimal 4GB
- Disk space minimal 5GB (untuk models)

### Core Dependencies
```
torch>=2.0.0
torchvision>=0.15.0
opencv-python
ultralytics>=8.0.0
matplotlib
seaborn
numpy
pandas
requests
```

## 🎯 Fitur Utama

### 1. Framework Installation (`1_setup_requirements.py`)
- Install semua dependencies otomatis
- Download pre-trained YOLO models
- Verifikasi instalasi

### 2. Sample Images (`2_download_sample_images.py`)
- Generate 20 synthetic test images
- Download dari public sources (opsional)
- Organize dalam folder `images_test/`

### 3. YOLO Comparison (`3_yolo_comparison.py`)
**Fitur:**
- Load multiple YOLO versions simultaneously
- Run inference pada 20 gambar
- Track detailed metrics:
  - Inference time per image
  - Total detections
  - Detections per class
  - Memory usage
- Save visualized results dengan bounding boxes
- Generate performance comparison charts

**Output:**
- `comparison_results.json` - Metrics dalam format JSON
- `comparison_visualization.png` - Bar charts perbandingan
- Folder untuk setiap model dengan hasil inference

### 4. Analysis Report (`4_analysis_report.py`)
**Laporan mencakup:**
- Executive Summary
- Detailed characteristics setiap model
- Performance metrics comparison
- Kelebihan & kelemahan setiap versi
- Use case recommendations
- Final recommendations

## 📊 Output Files

Setelah menjalankan script, anda akan mendapatkan:

```
results/
├── comparison_results.json
│   └── Detailed metrics untuk setiap model
│
├── comparison_visualization.png
│   └── 4 charts:
│       1. Average inference time
│       2. Total detections
│       3. Average detections per image
│       4. Overall performance score
│
├── analysis_report.md
│   └── Comprehensive report dengan rekomendasi
│
├── YOLOv8/detect/
│   └── Inference results dengan bounding boxes
│
├── YOLOv10/detect/
│   └── Inference results dengan bounding boxes
│
└── YOLOv11/detect/
    └── Inference results dengan bounding boxes
```

## 🔍 YOLO Models Overview

### YOLOv8
- **Release:** 2023
- **Strengths:** Balance akurasi-kecepatan, easy to use, large community
- **Best For:** Development, prototyping, learning

### YOLOv10
- **Release:** 2023
- **Strengths:** Fastest inference, NMS-free design, efficient
- **Best For:** Real-time applications, edge devices

### YOLOv11
- **Release:** 2024
- **Strengths:** Highest accuracy, best efficiency, improved architecture
- **Best For:** Production, accuracy-critical applications

### YOLOv26
- **Note:** Versi future/experimental (jika tersedia)
- **Expected:** Further improvements pada architecture

## 📈 Performance Comparison

Typical results (pada synthetic 20 images):

| Model | Inf. Time (ms) | Total Det. | Acc. Rating |
|-------|---|---|---|
| YOLOv8 | ~15-20 | ~100-120 | Good |
| YOLOv10 | ~10-15 | ~100-120 | Good (Fastest) |
| YOLOv11 | ~12-18 | ~110-130 | Best |
| YOLOv26 | TBD | TBD | TBD |

*Actual results depend on hardware, image content, and model size.*

## 🛠️ Customization

### Mengubah Jumlah Test Images
Edit di `3_yolo_comparison.py`, line ~120:
```python
images = sorted(images)[:20]  # Change 20 to your number
```

### Mengubah Confidence Threshold
Edit di `3_yolo_comparison.py`, line ~159:
```python
results = model(str(img_path), conf=0.3)  # Change 0.3
```

### Menggunakan Dataset Berbeda
1. Letakkan images di folder `data/`
2. Update path di `3_yolo_comparison.py`
3. Jalankan script

### Menggunakan Model Size Berbeda
Di `3_yolo_comparison.py`, ubah model configuration:
```python
self.yolo_versions = {
    'YOLOv8': 'yolov8n',  # nano (n), small (s), medium (m), large (l), xlarge (x)
    'YOLOv10': 'yolov10n',
    'YOLOv11': 'yolov11n',
}
```

## 🐛 Troubleshooting

### Issue: "No module named 'ultralytics'"
**Solution:**
```bash
pip install ultralytics
```

### Issue: CUDA/GPU not found
**Solution:** Script akan otomatis fallback ke CPU
- Training akan lebih lambat
- Inference tetap jalan normal

### Issue: Out of Memory
**Solution:** 
- Gunakan model size yang lebih kecil (nano/small)
- Reduce batch size
- Reduce image resolution

### Issue: Import errors pada PyTorch
**Solution:**
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## 📚 References

- [Ultralytics YOLOv8 Docs](https://docs.ultralytics.com/)
- [YOLOv10 GitHub](https://github.com/THU-MIG/yolov10)
- [YOLO Papers](https://arxiv.org/search/?query=yolo&searchtype=all)
- [Object Detection Benchmarks](https://paperswithcode.com/task/object-detection)

## 📝 Notes

- Script support Windows, Linux, dan macOS
- Automatic GPU detection dan usage
- Results dapat di-reproduce dengan seed yang sama
- Semua models pre-trained pada COCO dataset

## 🎓 Learning Outcomes

Setelah menjalankan project ini, anda akan memahami:
1. ✅ Perbedaan antara berbagai YOLO versions
2. ✅ Cara load dan run inference dengan YOLO
3. ✅ Metrics untuk evaluasi object detection
4. ✅ Trade-offs antara accuracy dan speed
5. ✅ Choosing the right model untuk specific use cases

## 📧 Support & Issues

Untuk issues atau questions:
1. Check troubleshooting section
2. Review error messages carefully
3. Update packages: `pip install --upgrade ultralytics torch`

## 📄 License

This project is for educational purposes.

---

**Last Updated:** 2024
**Author:** YOLO Comparison Framework
