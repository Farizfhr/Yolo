"""
Script untuk perbandingan YOLO v8, v10, v11, dan v26
- Load model
- Inferensi pada 20 gambar
- Analisis hasil
"""

import os
import cv2
import numpy as np
import json
import time
from pathlib import Path
from collections import defaultdict
import warnings

warnings.filterwarnings('ignore')

# Import untuk tracking metrics
import matplotlib.pyplot as plt
import seaborn as sns

class YOLOComparison:
    def __init__(self):
        self.results = defaultdict(dict)
        self.images_dir = Path("images_test")
        self.results_dir = Path("results")
        self.results_dir.mkdir(exist_ok=True)
        
        # Versi YOLO yang akan dibandingkan
        self.yolo_versions = {
            'YOLOv8': 'yolov8n',
            'YOLOv10': 'yolov10n',
            'YOLOv11': 'yolov11n',
        }
        
        print("=" * 70)
        print("YOLO MODELS COMPARISON FRAMEWORK")
        print("=" * 70)
    
    def load_models(self):
        """Load semua model YOLO"""
        print("\n" + "=" * 70)
        print("LOAD MODELS")
        print("=" * 70)
        
        models = {}
        
        # Load YOLOv8, v10, v11 menggunakan ultralytics
        try:
            from ultralytics import YOLO
            
            for version_name, model_size in self.yolo_versions.items():
                try:
                    print(f"\n[*] Loading {version_name} ({model_size})...")
                    start_time = time.time()
                    
                    if version_name == 'YOLOv8':
                        model = YOLO(f'{model_size}.pt')
                    elif version_name == 'YOLOv10':
                        # YOLOv10 juga tersedia di ultralytics dengan prefix yolov10
                        model = YOLO(f'{model_size}.pt')
                    elif version_name == 'YOLOv11':
                        # YOLOv11 adalah versi terbaru ultralytics
                        model = YOLO(f'{model_size}.pt')
                    
                    load_time = time.time() - start_time
                    models[version_name] = model
                    
                    print(f"[✓] {version_name} loaded successfully in {load_time:.2f}s")
                    
                    # Store model info
                    self.results[version_name]['load_time'] = load_time
                    
                except Exception as e:
                    print(f"[!] Error loading {version_name}: {e}")
                    print(f"[*] Attempting alternative method...")
        
        except ImportError as e:
            print(f"\n[✗] Error: {e}")
            print("[*] Please install: pip install ultralytics")
            return None
        
        return models
    
    def get_test_images(self):
        """Get list of test images"""
        images = list(self.images_dir.glob("*.jpg")) + list(self.images_dir.glob("*.png"))
        images = sorted(images)[:20]  # Ambil max 20 images
        
        if not images:
            print("[!] No images found in images_test directory")
            return []
        
        print(f"\n[✓] Found {len(images)} test images")
        return images
    
    def run_inference(self, models):
        """Run inference pada 20 gambar"""
        print("\n" + "=" * 70)
        print("INFERENCE ON TEST IMAGES")
        print("=" * 70)
        
        test_images = self.get_test_images()
        
        if not test_images:
            print("[✗] No test images available")
            return
        
        inference_metrics = defaultdict(lambda: {
            'total_time': 0,
            'avg_time_per_image': 0,
            'total_detections': 0,
            'avg_detections_per_image': 0,
            'detections_per_class': defaultdict(int)
        })
        
        for version_name, model in models.items():
            print(f"\n[*] Running inference with {version_name}...")
            print("-" * 70)
            
            version_start = time.time()
            total_detections = 0
            detections_per_class = defaultdict(int)
            
            for idx, img_path in enumerate(test_images, 1):
                try:
                    # Run inference
                    start_time = time.time()
                    results = model(str(img_path), verbose=False, conf=0.3)
                    inference_time = time.time() - start_time
                    
                    # Extract detections
                    if results and len(results) > 0:
                        result = results[0]
                        boxes = result.boxes
                        num_detections = len(boxes) if boxes is not None else 0
                        total_detections += num_detections
                        
                        # Count detections per class
                        if hasattr(result, 'names'):
                            names = result.names
                            if boxes is not None and hasattr(boxes, 'cls'):
                                for cls_id in boxes.cls:
                                    class_name = names.get(int(cls_id), 'Unknown')
                                    detections_per_class[class_name] += 1
                    
                    print(f"  Image {idx:2d}/20: {inference_time*1000:6.2f}ms - "
                          f"{num_detections} detections")
                    
                    inference_metrics[version_name]['total_time'] += inference_time
                    
                except Exception as e:
                    print(f"  Image {idx:2d}/20: [ERROR] {e}")
            
            total_time = time.time() - version_start
            avg_time = total_time / len(test_images)
            avg_detections = total_detections / len(test_images)
            
            # Store metrics
            inference_metrics[version_name]['total_time'] = total_time
            inference_metrics[version_name]['avg_time_per_image'] = avg_time
            inference_metrics[version_name]['total_detections'] = total_detections
            inference_metrics[version_name]['avg_detections_per_image'] = avg_detections
            inference_metrics[version_name]['detections_per_class'] = dict(detections_per_class)
            
            print(f"\n[✓] {version_name} Summary:")
            print(f"    Total time: {total_time:.2f}s")
            print(f"    Avg time per image: {avg_time*1000:.2f}ms")
            print(f"    Total detections: {total_detections}")
            print(f"    Avg detections per image: {avg_detections:.2f}")
            print(f"    Classes detected: {dict(detections_per_class)}")
        
        self.inference_metrics = inference_metrics
        return inference_metrics
    
    def save_detailed_results(self, models):
        """Save detailed inference results dengan visualisasi"""
        print("\n" + "=" * 70)
        print("SAVING DETAILED RESULTS")
        print("=" * 70)
        
        test_images = self.get_test_images()
        
        for version_name, model in models.items():
            print(f"\n[*] Processing {version_name} results...")
            
            version_dir = self.results_dir / version_name
            version_dir.mkdir(exist_ok=True)
            
            for idx, img_path in enumerate(test_images, 1):
                try:
                    # Run inference with visualization
                    results = model.predict(
                        source=str(img_path),
                        save=True,
                        project=str(version_dir),
                        name=f'detect',
                        exist_ok=True,
                        conf=0.3,
                        verbose=False
                    )
                    
                except Exception as e:
                    print(f"  [!] Error processing image {idx}: {e}")
            
            print(f"[✓] Results saved to {version_dir}")
    
    def analyze_results(self):
        """Analisis hasil perbandingan"""
        print("\n" + "=" * 70)
        print("ANALYSIS & COMPARISON")
        print("=" * 70)
        
        if not hasattr(self, 'inference_metrics'):
            print("[!] No inference metrics available")
            return
        
        # Create comparison table
        comparison_data = []
        
        for version_name, metrics in self.inference_metrics.items():
            comparison_data.append({
                'Model': version_name,
                'Avg Inference Time (ms)': f"{metrics['avg_time_per_image']*1000:.2f}",
                'Total Detections': metrics['total_detections'],
                'Avg Detections/Image': f"{metrics['avg_detections_per_image']:.2f}",
                'Total Time (s)': f"{metrics['total_time']:.2f}"
            })
        
        print("\n[*] COMPARISON TABLE:")
        print("-" * 90)
        for row in comparison_data:
            print(f"  {row['Model']:10s} | "
                  f"Avg Time: {row['Avg Inference Time (ms)']:8s}ms | "
                  f"Total Det: {row['Total Detections']:3d} | "
                  f"Avg Det/Img: {row['Avg Detections/Image']:5s}")
        print("-" * 90)
        
        # Save results ke JSON
        results_file = self.results_dir / "comparison_results.json"
        with open(results_file, 'w') as f:
            json.dump(comparison_data, f, indent=2)
        
        print(f"\n[✓] Results saved to {results_file}")
        
        return comparison_data
    
    def create_visualizations(self):
        """Buat visualisasi hasil perbandingan"""
        print("\n" + "=" * 70)
        print("CREATING VISUALIZATIONS")
        print("=" * 70)
        
        if not hasattr(self, 'inference_metrics'):
            print("[!] No metrics to visualize")
            return
        
        try:
            # Extract data untuk visualisasi
            versions = list(self.inference_metrics.keys())
            avg_times = [self.inference_metrics[v]['avg_time_per_image']*1000 
                        for v in versions]
            total_detections = [self.inference_metrics[v]['total_detections'] 
                               for v in versions]
            avg_detections = [self.inference_metrics[v]['avg_detections_per_image'] 
                             for v in versions]
            
            # Create figure dengan subplots
            fig, axes = plt.subplots(2, 2, figsize=(14, 10))
            fig.suptitle('YOLO Models Comparison', fontsize=16, fontweight='bold')
            
            # Plot 1: Inference Time
            axes[0, 0].bar(versions, avg_times, color='skyblue', edgecolor='navy')
            axes[0, 0].set_ylabel('Time (ms)', fontweight='bold')
            axes[0, 0].set_title('Avg Inference Time per Image')
            axes[0, 0].grid(axis='y', alpha=0.3)
            for i, v in enumerate(avg_times):
                axes[0, 0].text(i, v, f'{v:.2f}', ha='center', va='bottom')
            
            # Plot 2: Total Detections
            axes[0, 1].bar(versions, total_detections, color='lightcoral', edgecolor='darkred')
            axes[0, 1].set_ylabel('Count', fontweight='bold')
            axes[0, 1].set_title('Total Detections (20 images)')
            axes[0, 1].grid(axis='y', alpha=0.3)
            for i, v in enumerate(total_detections):
                axes[0, 1].text(i, v, f'{v}', ha='center', va='bottom')
            
            # Plot 3: Average Detections per Image
            axes[1, 0].bar(versions, avg_detections, color='lightgreen', edgecolor='darkgreen')
            axes[1, 0].set_ylabel('Average Count', fontweight='bold')
            axes[1, 0].set_title('Avg Detections per Image')
            axes[1, 0].grid(axis='y', alpha=0.3)
            for i, v in enumerate(avg_detections):
                axes[1, 0].text(i, v, f'{v:.2f}', ha='center', va='bottom')
            
            # Plot 4: Performance Score (normalized)
            # Lower time = better, higher detections = better
            speed_score = [max(avg_times)/t for t in avg_times]
            detection_score = [d/max(total_detections) for d in total_detections]
            combined_score = [s*0.6 + d*0.4 for s, d in zip(speed_score, detection_score)]
            
            axes[1, 1].bar(versions, combined_score, color='gold', edgecolor='orange')
            axes[1, 1].set_ylabel('Score', fontweight='bold')
            axes[1, 1].set_title('Overall Performance Score\n(60% Speed + 40% Detection)')
            axes[1, 1].grid(axis='y', alpha=0.3)
            for i, v in enumerate(combined_score):
                axes[1, 1].text(i, v, f'{v:.2f}', ha='center', va='bottom')
            
            plt.tight_layout()
            
            # Save visualization
            viz_file = self.results_dir / "comparison_visualization.png"
            plt.savefig(viz_file, dpi=300, bbox_inches='tight')
            print(f"\n[✓] Visualization saved to {viz_file}")
            
            plt.close()
            
        except Exception as e:
            print(f"[!] Error creating visualizations: {e}")

def main():
    """Main execution"""
    try:
        # Initialize comparison framework
        comparison = YOLOComparison()
        
        # Load models
        models = comparison.load_models()
        
        if not models:
            print("\n[✗] Failed to load models")
            return
        
        # Run inference
        comparison.run_inference(models)
        
        # Save detailed results with visualizations
        comparison.save_detailed_results(models)
        
        # Analyze results
        comparison.analyze_results()
        
        # Create visualizations
        comparison.create_visualizations()
        
        print("\n" + "=" * 70)
        print("COMPARISON COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print(f"\nResults saved in: {comparison.results_dir}")
        print("\nCheck the following files:")
        print("  - comparison_results.json (detailed metrics)")
        print("  - comparison_visualization.png (performance charts)")
        print("  - Each YOLO version folder (inference results)")
        
    except Exception as e:
        print(f"\n[✗] Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
