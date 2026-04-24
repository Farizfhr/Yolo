"""
Advanced Configuration untuk YOLO Comparison
Allows fine-tuning setiap aspek dari comparison
"""

# ============================================================================
# MODEL CONFIGURATION
# ============================================================================

MODELS_CONFIG = {
    'YOLOv8': {
        'enabled': True,
        'model_sizes': ['n'],  # Options: 'n', 's', 'm', 'l', 'x'
        'source': 'ultralytics',
        'aliases': ['yolov8n', 'yolov8s', 'yolov8m']
    },
    'YOLOv10': {
        'enabled': True,
        'model_sizes': ['n'],  # Options: 'n', 's', 'm', 'l', 'x'
        'source': 'ultralytics',
        'aliases': ['yolov10n', 'yolov10s', 'yolov10m']
    },
    'YOLOv11': {
        'enabled': True,
        'model_sizes': ['n'],  # Options: 'n', 's', 'm', 'l', 'x'
        'source': 'ultralytics',
        'aliases': ['yolov11n', 'yolov11s', 'yolov11m']
    },
}

# ============================================================================
# INFERENCE CONFIGURATION
# ============================================================================

INFERENCE_CONFIG = {
    'num_test_images': 20,           # Number of images to test
    'confidence_threshold': 0.3,      # Confidence threshold (0.0-1.0)
    'iou_threshold': 0.45,            # IOU threshold for NMS
    'max_detections': 300,            # Max detections per image
    'device': 'auto',                 # 'auto', 'cpu', 'cuda:0', 'cuda:1'
    'verbose': False,                 # Print detailed output
    'half_precision': False,          # Use FP16 precision (faster, less accurate)
    'batch_size': 1,                  # Batch size for inference
}

# ============================================================================
# IMAGE CONFIGURATION
# ============================================================================

IMAGE_CONFIG = {
    'generate_synthetic': True,       # Generate synthetic images if none found
    'image_size': 640,                # Standard YOLO size
    'image_format': ['jpg', 'png'],   # Supported formats
    'synthetic_image_config': {
        'width': 640,
        'height': 640,
        'num_shapes': 5,              # Number of shapes per image
        'noise_level': 0.2,           # Background noise (0-1)
        'brightness_variation': 0.3,  # Color variation
    }
}

# ============================================================================
# OUTPUT CONFIGURATION
# ============================================================================

OUTPUT_CONFIG = {
    'save_results': True,
    'results_dir': 'results',
    'save_visualizations': True,
    'save_json_metrics': True,
    'save_csv_report': False,
    'visualization_dpi': 300,
    'keep_inference_images': True,   # Keep bounding box images
}

# ============================================================================
# ANALYSIS CONFIGURATION
# ============================================================================

ANALYSIS_CONFIG = {
    'generate_report': True,
    'report_format': 'markdown',      # 'markdown', 'html'
    'include_recommendations': True,
    'create_charts': True,
    'chart_types': [
        'inference_time',             # Bar chart of inference times
        'total_detections',           # Bar chart of total detections
        'avg_detections_per_image',   # Bar chart of avg detections
        'performance_score',          # Composite score chart
        'speed_accuracy_tradeoff',    # Scatter plot
    ]
}

# ============================================================================
# PERFORMANCE SCORING (untuk Overall Performance Score)
# ============================================================================

SCORING_CONFIG = {
    'speed_weight': 0.6,              # Weight untuk speed (0-1)
    'accuracy_weight': 0.4,           # Weight untuk accuracy (0-1)
    'normalize_scores': True,         # Normalize to 0-1 range
    'include_memory_metric': False,   # Include memory usage in score
}

# ============================================================================
# ADVANCED OPTIONS
# ============================================================================

ADVANCED_CONFIG = {
    'track_memory_usage': True,       # Track GPU/CPU memory
    'measure_warmup_time': True,      # Measure first run vs subsequent
    'save_model_info': True,          # Save detailed model info
    'compare_model_sizes': False,     # Compare model file sizes
    'benchmark_mode': False,          # Run multiple times untuk avg
    'benchmark_iterations': 3,        # Iterations for benchmarking
    'timeout_per_image': 60,          # Timeout (seconds) per image
}

# ============================================================================
# ENVIRONMENT CONFIGURATION
# ============================================================================

ENV_CONFIG = {
    'use_gpu_if_available': True,     # Try to use GPU
    'cuda_device': 0,                 # Which CUDA device to use
    'num_workers': 4,                 # Workers for data loading
    'pin_memory': True,               # Pin memory for faster transfer
    'seed': 42,                       # Random seed untuk reproducibility
}

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_model_name(version, size):
    """Generate model name dari version dan size"""
    return f"{version.lower()}{size}"

def get_all_models():
    """Get list semua models yang enabled"""
    models = []
    for version, config in MODELS_CONFIG.items():
        if config['enabled']:
            for size in config['model_sizes']:
                models.append(f"{version}_{size}")
    return models

def validate_config():
    """Validate configuration values"""
    errors = []
    
    # Check inference config
    if not 0.0 <= INFERENCE_CONFIG['confidence_threshold'] <= 1.0:
        errors.append("confidence_threshold must be between 0.0 and 1.0")
    
    if not 0.0 <= INFERENCE_CONFIG['iou_threshold'] <= 1.0:
        errors.append("iou_threshold must be between 0.0 and 1.0")
    
    # Check scoring config
    if abs(SCORING_CONFIG['speed_weight'] + SCORING_CONFIG['accuracy_weight'] - 1.0) > 0.01:
        errors.append("speed_weight + accuracy_weight must equal 1.0")
    
    # Check image config
    if IMAGE_CONFIG['image_size'] < 320 or IMAGE_CONFIG['image_size'] > 1280:
        errors.append("image_size should be between 320 and 1280")
    
    return errors

def print_config_summary():
    """Print configuration summary"""
    print("\n" + "="*70)
    print("YOLO COMPARISON - CONFIGURATION SUMMARY")
    print("="*70)
    
    print("\n📋 MODELS:")
    for version, config in MODELS_CONFIG.items():
        status = "✓ ENABLED" if config['enabled'] else "✗ DISABLED"
        sizes = ', '.join(config['model_sizes'])
        print(f"  {version:12} {status:15} (Sizes: {sizes})")
    
    print("\n⚙️  INFERENCE SETTINGS:")
    print(f"  Test Images:          {INFERENCE_CONFIG['num_test_images']}")
    print(f"  Confidence Threshold: {INFERENCE_CONFIG['confidence_threshold']}")
    print(f"  Device:              {INFERENCE_CONFIG['device']}")
    print(f"  Half Precision:      {INFERENCE_CONFIG['half_precision']}")
    
    print("\n📊 ANALYSIS SETTINGS:")
    print(f"  Generate Report:     {ANALYSIS_CONFIG['generate_report']}")
    print(f"  Create Charts:       {ANALYSIS_CONFIG['create_charts']}")
    print(f"  Speed Weight:        {SCORING_CONFIG['speed_weight']*100:.0f}%")
    print(f"  Accuracy Weight:     {SCORING_CONFIG['accuracy_weight']*100:.0f}%")
    
    print("\n" + "="*70)

if __name__ == "__main__":
    # Validate configuration
    errors = validate_config()
    
    if errors:
        print("\n❌ CONFIGURATION ERRORS:")
        for error in errors:
            print(f"  - {error}")
    else:
        print("\n✓ Configuration is valid!")
    
    # Print summary
    print_config_summary()
