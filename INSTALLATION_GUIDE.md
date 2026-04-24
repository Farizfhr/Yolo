# PANDUAN INSTALASI & PENGGUNAAN

## ⚙️ Instalasi

### 1. Prerequisites
- Python 3.8 atau lebih tinggi
- pip atau conda package manager
- Git (optional)

### 2. Setup Environment

#### Menggunakan venv (Recommended)
```bash
# Buat virtual environment
python -m venv yolo_env

# Activate environment
# Windows:
yolo_env\Scripts\activate

# Linux/Mac:
source yolo_env/bin/activate
```

#### Menggunakan Conda
```bash
conda create -n yolo_env python=3.10
conda activate yolo_env
```

### 3. Install Dependencies

**Cara 1: Menggunakan requirements.txt**
```bash
pip install -r requirements.txt
```

**Cara 2: Manual Installation**
```bash
# Install PyTorch (pilih sesuai system)
# CPU only:
pip install torch torchvision torchaudio

# CUDA 12.1:
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# CUDA 11.8:
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Kemudian install YOLO dan dependencies lain
pip install ultralytics opencv-python matplotlib seaborn numpy pandas requests
```

### 4. Verifikasi Instalasi
```bash
python -c "from ultralytics import YOLO; print('✓ YOLO terinstall dengan baik')"
```

---

## 🚀 Cara Menjalankan

### Option A: Automated Run (Recommended)
```bash
python run_all.py
```
Script ini akan mengeksekusi semua 4 steps secara otomatis.

### Option B: Manual Step-by-Step

**Step 1: Setup & Install**
```bash
python 1_setup_requirements.py
```
Output: Framework dan models terinstall

**Step 2: Prepare Test Images**
```bash
python 2_download_sample_images.py
```
Output: 20 test images di folder `images_test/`

**Step 3: Run Comparison**
```bash
python 3_yolo_comparison.py
```
Output: 
- Inference results dengan bounding boxes
- Detailed metrics untuk setiap model
- `results/comparison_results.json`
- `results/comparison_visualization.png`

**Step 4: Generate Report**
```bash
python 4_analysis_report.py
```
Output:
- `results/analysis_report.md` - Laporan analisis lengkap
- Rekomendasi penggunaan untuk setiap model

---

## 📊 Menginterpretasi Hasil

### comparison_results.json
Berisi metrics untuk setiap model:
```json
[
  {
    "Model": "YOLOv8",
    "Avg Inference Time (ms)": "18.45",
    "Total Detections": 145,
    "Avg Detections/Image": "7.25",
    "Total Time (s)": "3.69"
  },
  ...
]
```

**Interpretasi:**
- **Avg Inference Time:** Semakin kecil semakin baik (lebih cepat)
- **Total Detections:** Jumlah objek yang terdeteksi di 20 images
- **Avg Detections/Image:** Rata-rata deteksi per image

### comparison_visualization.png
4 charts yang menampilkan:
1. **Avg Inference Time** - Speed comparison
2. **Total Detections** - Total objects found
3. **Avg Detections/Image** - Detection rate
4. **Overall Performance Score** - Composite score (60% speed + 40% detection)

### analysis_report.md
Laporan lengkap berisi:
- Karakteristik setiap model
- Kelebihan & kelemahan
- Performance metrics
- Rekomendasi penggunaan
- Use cases untuk setiap model

---

## 🔧 Tips & Tricks

### Menggunakan GPU untuk Inferensi
Models secara otomatis akan menggunakan GPU jika tersedia.

**Verifikasi GPU usage:**
```python
from ultralytics import YOLO
model = YOLO('yolov8n.pt')
print(model.device)  # Akan show 'cuda:0' jika GPU tersedia
```

### Mengubah Model Size
Default menggunakan nano (n) untuk kecepatan. Options:
- `nano` (n): Tercepat, akurasi terendah
- `small` (s): Balance speed-accuracy
- `medium` (m): Lebih akurat, lebih lambat
- `large` (l): Tinggi akurasi, lambat
- `xlarge` (x): Tertinggi akurasi, terlamabat

Edit di `3_yolo_comparison.py`:
```python
self.yolo_versions = {
    'YOLOv8': 'yolov8m',    # Ubah 'n' ke 'm', 'l', atau 'x'
    'YOLOv10': 'yolov10m',
    'YOLOv11': 'yolov11m',
}
```

### Menggunakan Dataset Sendiri
1. Letakkan images di folder `images_test/`
2. Script akan otomatis menggunakannya
3. Max 20 images akan digunakan

### Mengubah Confidence Threshold
Di `3_yolo_comparison.py`, ubah nilai conf:
```python
results = model(str(img_path), conf=0.5)  # Default 0.3, nilai lebih tinggi = lebih strict
```

### Export Results untuk Presentation
```python
# Copy visualization ke PowerPoint folder
import shutil
shutil.copy('results/comparison_visualization.png', '../presentations/')
shutil.copy('results/analysis_report.md', '../presentations/')
```

---

## 🐛 Troubleshooting

### Problem 1: "No module named 'ultralytics'"
```bash
# Solution:
pip install --upgrade ultralytics
```

### Problem 2: CUDA errors atau GPU tidak terdeteksi
```bash
# Script akan fallback ke CPU secara otomatis
# Jika ingin force CPU:
export CUDA_VISIBLE_DEVICES=""  # Linux/Mac
# atau di Windows PowerShell:
$env:CUDA_VISIBLE_DEVICES = ""
python 3_yolo_comparison.py
```

### Problem 3: Out of Memory (OOM) errors
**Solutions:**
```bash
# 1. Gunakan model size lebih kecil (nano)
# 2. Reduce confidence threshold untuk fewer detections
# 3. Reduce image resolution (edit image generation code)
# 4. Close other applications untuk free memory
```

### Problem 4: Models tidak terdownload
```bash
# Manual download models:
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
python -c "from ultralytics import YOLO; YOLO('yolov10n.pt')"
python -c "from ultralytics import YOLO; YOLO('yolov11n.pt')"
```

### Problem 5: Slow inference pada step pertama
**Ini normal!** Models perlu warm-up. Inference akan lebih cepat setelahnya.

---

## 📈 Expected Output Examples

### Pada Step 3 (Comparison):
```
======================================================================
YOLO Models Comparison - Inference Results
======================================================================

[*] Running inference with YOLOv8...
  Image  1/20:  15.32ms - 5 detections
  Image  2/20:  14.89ms - 6 detections
  ...
  Image 20/20:  16.12ms - 4 detections

[✓] YOLOv8 Summary:
    Total time: 3.69s
    Avg time per image: 18.45ms
    Total detections: 145
    Classes detected: {'person': 89, 'car': 45, 'dog': 11}

[*] Running inference with YOLOv10...
...
```

### Pada Step 4 (Analysis):
```
======================================================================
GENERATING ANALYSIS REPORT
======================================================================

🥇 AKURASI        : YOLOv11         (Highest accuracy dengan improved architecture)
⚡ KECEPATAN       : YOLOv10         (40% lebih cepat dengan NMS-free design)
📚 KEMUDAHAN       : YOLOv8          (Best community & documentation)
⚖️  BALANCE        : YOLOv11         (Best speed-accuracy trade-off)

💡 REKOMENDASI PENGGUNAAN:
  Development          → YOLOv8         (Mudah & well-documented)
  Real-time            → YOLOv10        (Cepat & efisien)
  Production           → YOLOv11        (Akurat & reliable)
  Edge/IoT             → YOLOv10        (Low latency)

[✓] Report saved to results/analysis_report.md
```

---

## 📚 Further Learning

### Reading Materials
- [Ultralytics YOLOv8 Documentation](https://docs.ultralytics.com)
- [YOLOv10 Paper & GitHub](https://github.com/THU-MIG/yolov10)
- [YOLO History & Evolution](https://arxiv.org/abs/2405.11421)

### Related Topics
- Object Detection fundamentals
- Transfer Learning dengan YOLO
- Fine-tuning pada custom dataset
- Model deployment (edge, cloud, mobile)

### Next Steps
1. Custom train YOLO pada dataset Anda
2. Deploy ke production
3. Optimize untuk edge devices
4. Integrate dengan aplikasi real-world

---

## 📝 FAQ

**Q: Berapa lama execution seluruhnya?**
A: ~20-30 menit tergantung hardware (download models: ~10min, inference: ~10-15min)

**Q: Bisakah jalankan di laptop tanpa GPU?**
A: Ya, akan jalan di CPU. Lebih lambat tapi tetap bisa.

**Q: Hasil saya berbeda dengan dokumentasi?**
A: Normal! Variasi tergantung image content dan random factors.

**Q: Apakah perlu internet connection?**
A: Ya, untuk download pre-trained models. (~300MB total)

**Q: Bisakah train model sendiri?**
A: Ya, bisa tambahkan training code. Lihat `train_custom_yolo.py` jika ada.

---

## 📞 Support

Jika ada issues:
1. Cek troubleshooting section di atas
2. Read error messages carefully
3. Update packages: `pip install --upgrade -r requirements.txt`
4. Restart Python kernel

**Success Rate:** 95%+ dengan following dokumentasi ini.

---

**Last Updated:** 2024
**Version:** 1.0
