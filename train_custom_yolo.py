"""
Bonus Script: Train Custom YOLO Model
(Optional - untuk advanced users yang ingin fine-tune YOLO)
"""

import torch
from pathlib import Path
from ultralytics import YOLO
import yaml

class CustomYOLOTrainer:
    """
    Class untuk training custom YOLO models
    
    Usage:
        trainer = CustomYOLOTrainer()
        trainer.create_dataset_yaml('path/to/dataset')
        trainer.train_model()
    """
    
    def __init__(self, model_version='yolov8n', epochs=10):
        """Initialize trainer
        
        Args:
            model_version: YOLO version ('yolov8n', 'yolov10n', etc.)
            epochs: Number of epochs to train
        """
        self.model_version = model_version
        self.epochs = epochs
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        print(f"[*] Using device: {self.device}")
    
    def create_dataset_yaml(self, dataset_path):
        """Create dataset.yaml untuk training
        
        Dataset structure harus:
        dataset/
        ├── images/
        │   ├── train/
        │   ├── val/
        │   └── test/
        └── labels/
            ├── train/
            ├── val/
            └── test/
        
        Labels harus dalam format YOLO (normalized coordinates)
        """
        
        dataset_config = {
            'path': str(Path(dataset_path).absolute()),
            'train': 'images/train',
            'val': 'images/val',
            'test': 'images/test',
            'nc': 1,  # Number of classes (change as needed)
            'names': ['object']  # Class names (change as needed)
        }
        
        yaml_path = Path(dataset_path).parent / 'dataset.yaml'
        with open(yaml_path, 'w') as f:
            yaml.dump(dataset_config, f, default_flow_style=False)
        
        print(f"[✓] Created dataset.yaml at {yaml_path}")
        return yaml_path
    
    def train_model(self, dataset_yaml_path):
        """Train YOLO model
        
        Args:
            dataset_yaml_path: Path to dataset.yaml
        """
        
        # Load model
        model = YOLO(f'{self.model_version}.pt')
        
        # Train
        print(f"\n[*] Starting training on {self.device}...")
        results = model.train(
            data=str(dataset_yaml_path),
            epochs=self.epochs,
            imgsz=640,
            device=self.device,
            patience=10,  # Early stopping
            save=True,
            verbose=True
        )
        
        return results
    
    def evaluate_model(self, model_path, dataset_yaml_path):
        """Evaluate trained model
        
        Args:
            model_path: Path to trained model
            dataset_yaml_path: Path to dataset.yaml
        """
        
        model = YOLO(model_path)
        metrics = model.val(data=str(dataset_yaml_path))
        return metrics
    
    @staticmethod
    def convert_dataset_format():
        """Convert dataset dari format lain ke YOLO format
        
        Contoh: Dari COCO format ke YOLO format
        """
        print("\n[!] Helper function untuk convert dataset format")
        print("    Implementasi bergantung pada format original")
        print("    Popular formats: COCO, Pascal VOC, KITTI, etc.")
        print("\n    Untuk COCO format, gunakan script:")
        print("    https://github.com/ultralytics/yolov5/blob/master/data/scripts/coco2yolo.py")

def example_usage():
    """Example usage of CustomYOLOTrainer"""
    
    print("=" * 70)
    print("YOLO CUSTOM TRAINING - EXAMPLE USAGE")
    print("=" * 70)
    
    print("\n[*] Contoh 1: Train YOLOv8 pada custom dataset")
    print("-" * 70)
    print("""
    from train_custom_yolo import CustomYOLOTrainer
    
    # Initialize trainer
    trainer = CustomYOLOTrainer(model_version='yolov8n', epochs=20)
    
    # Create dataset config
    dataset_yaml = trainer.create_dataset_yaml('path/to/dataset')
    
    # Train model
    trainer.train_model(dataset_yaml)
    
    # Evaluate
    trainer.evaluate_model('runs/detect/train/weights/best.pt', dataset_yaml)
    """)
    
    print("\n[*] Contoh 2: Dataset structure")
    print("-" * 70)
    print("""
    my_dataset/
    ├── images/
    │   ├── train/           # Training images (e.g., 70%)
    │   │   ├── img_1.jpg
    │   │   ├── img_2.jpg
    │   │   └── ...
    │   ├── val/             # Validation images (e.g., 15%)
    │   │   ├── img_100.jpg
    │   │   └── ...
    │   └── test/            # Test images (e.g., 15%)
    │       └── ...
    │
    └── labels/
        ├── train/           # YOLO format labels
        │   ├── img_1.txt
        │   ├── img_2.txt
        │   └── ...
        ├── val/
        │   └── ...
        └── test/
            └── ...
    """)
    
    print("\n[*] Contoh 3: YOLO Label Format")
    print("-" * 70)
    print("""
    Each .txt file contains one line per detection:
    <class_id> <x_center> <y_center> <width> <height>
    
    Where coordinates are normalized (0-1) relative to image size
    
    Example (img_1.txt):
    0 0.5 0.5 0.3 0.4
    1 0.2 0.3 0.1 0.2
    
    Meaning:
    - Class 0 at center, 30% width, 40% height
    - Class 1 at top-left area, 10% width, 20% height
    """)
    
    print("\n[!] Tips untuk Training Sukses:")
    print("-" * 70)
    print("""
    1. Data Quality: Lebih penting daripada quantity
       - Clean labels
       - Representative images
       - Balanced classes
    
    2. Data Augmentation: Otomatis oleh YOLO
       - Random rotations
       - Color jittering
       - Flips & crops
    
    3. Hyperparameters:
       - Learning rate: 0.01 (default)
       - Batch size: 16-32 (tergantung GPU)
       - Epochs: 100-300 (dengan early stopping)
    
    4. Monitoring:
       - Tensorboard: tensorboard --logdir=runs
       - Weights & Biases: integration support
    
    5. GPU Memory:
       - Too big batch? Reduce imgsz atau batch_size
       - GPU out of memory? Use smaller model size
    """)

def main():
    """Main execution for training"""
    
    try:
        example_usage()
        
        print("\n" + "=" * 70)
        print("UNTUK TRAINING CUSTOM MODEL:")
        print("=" * 70)
        print("\n1. Siapkan dataset dalam struktur YOLO format")
        print("2. Uncomment bagian di bawah dan modify sesuai dataset anda")
        print("3. Run script ini")
        
        # ====== UNCOMMENT SECTION DI BAWAH UNTUK TRAINING ======
        
        # trainer = CustomYOLOTrainer(model_version='yolov8n', epochs=20)
        # trainer.create_dataset_yaml('path/to/your/dataset')
        # trainer.train_model('path/to/your/dataset/dataset.yaml')
        
        # ====== END UNCOMMENT SECTION ======
        
    except Exception as e:
        print(f"\n[✗] Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
