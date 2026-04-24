"""
Script untuk download 20 sample images untuk testing
Menggunakan dataset sederhana dari Coco (bukan coco128)
"""

import os
import requests
import cv2
import numpy as np
from pathlib import Path

def create_sample_images():
    """
    Membuat sample images sederhana menggunakan random shapes dan objects
    atau download dari URL publik
    """
    
    images_dir = Path("images_test")
    images_dir.mkdir(exist_ok=True)
    
    print("=" * 60)
    print("PERSIAPAN SAMPLE IMAGES")
    print("=" * 60)
    
    # Sample image URLs (object detection dataset)
    # Menggunakan images dari berbagai sumber publik
    sample_urls = [
        # Person detection
        "https://raw.githubusercontent.com/ultralytics/yolov5/master/data/images/bus.jpg",
        "https://raw.githubusercontent.com/ultralytics/yolov5/master/data/images/zidane.jpg",
        # Buat additional images menggunakan OpenCV
    ]
    
    print("\n[*] Membuat 20 sample images untuk testing...")
    
    # Jika tidak bisa download, generate synthetic images
    try:
        for i, url in enumerate(sample_urls, 1):
            try:
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    with open(images_dir / f"sample_{i:02d}.jpg", "wb") as f:
                        f.write(response.content)
                    print(f"[✓] Downloaded image {i}")
            except:
                print(f"[!] Failed to download image {i}")
    except:
        pass
    
    # Generate synthetic images jika belum cukup
    current_count = len(list(images_dir.glob("*.jpg")))
    
    if current_count < 20:
        print(f"\n[*] Membuat {20 - current_count} synthetic images...")
        for i in range(current_count, 20):
            # Create synthetic image with objects
            img = np.random.randint(0, 255, (640, 480, 3), dtype=np.uint8)
            
            # Add some shapes (simulate objects)
            # Draw rectangles
            cv2.rectangle(img, (50, 50), (200, 200), (0, 255, 0), 2)
            cv2.rectangle(img, (300, 100), (450, 250), (255, 0, 0), 2)
            
            # Draw circles
            cv2.circle(img, (100, 400), 30, (0, 0, 255), 2)
            cv2.circle(img, (350, 450), 40, (255, 255, 0), 2)
            
            # Add some text
            cv2.putText(img, f"Image {i+1}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            
            filepath = images_dir / f"sample_{i+1:02d}.jpg"
            cv2.imwrite(str(filepath), img)
            print(f"[✓] Generated synthetic image {i+1}/20")
    
    total_images = len(list(images_dir.glob("*.jpg")))
    print(f"\n[✓] Total images siap: {total_images}")
    print(f"[*] Lokasi: {images_dir.resolve()}")
    
    return images_dir

if __name__ == "__main__":
    create_sample_images()
