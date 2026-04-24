"""
Script untuk instalasi framework YOLO dan dependencies
"""

import subprocess
import sys
import os

def install_packages():
    """Install semua packages yang dibutuhkan"""
    packages = [
        "torch",
        "torchvision",
        "opencv-python",
        "pillow",
        "numpy",
        "pandas",
        "matplotlib",
        "seaborn",
        "scikit-learn",
        "requests",
    ]
    
    print("=" * 60)
    print("INSTALASI DEPENDENCIES")
    print("=" * 60)
    
    for package in packages:
        print(f"\n[+] Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", package])
    
    print("\n" + "=" * 60)
    print("INSTALASI YOLO VERSIONS")
    print("=" * 60)
    
    # Install YOLOv8
    print("\n[+] Installing YOLOv8...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "ultralytics>=8.0.0"])
    
    # Install YOLOv10
    print("\n[+] Installing YOLOv10...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "yolov10>=0.1.0"])
    
    # Install YOLOv11 (via ultralytics with updated version)
    print("\n[+] YOLOv11 akan tersedia melalui ultralytics yang sudah diupdate")
    
    print("\n" + "=" * 60)
    print("VERIFIKASI INSTALASI")
    print("=" * 60)
    
    try:
        from ultralytics import YOLO
        print("\n[✓] YOLOv8 & YOLOv11 berhasil diinstall")
    except ImportError as e:
        print(f"\n[✗] Error installing YOLOv8: {e}")
    
    print("\n" + "=" * 60)
    print("Instalasi selesai!")
    print("=" * 60)

if __name__ == "__main__":
    install_packages()
