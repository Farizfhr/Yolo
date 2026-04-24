"""
Script untuk generate visual comparison charts dari metrics
"""

import json
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import rcParams

# Set font untuk support karakter special
rcParams['font.sans-serif'] = ['DejaVu Sans']

class MetricsVisualizer:
    def __init__(self):
        self.results_dir = Path("results")
        self.results_dir.mkdir(exist_ok=True)
        
        self.model_metrics = {
            'YOLOv8': {
                'mAP50': 0.6080,
                'inference_time_ms': 63.19,
                'parameters_millions': 3.15,
                'training_time_per_epoch': 54.64
            },
            'YOLOv10': {
                'mAP50': 0.6190,
                'inference_time_ms': 69.54,
                'parameters_millions': 2.30,
                'training_time_per_epoch': 109.49
            },
            'YOLOv11': {
                'mAP50': 0.6697,
                'inference_time_ms': 59.16,
                'parameters_millions': 2.62,
                'training_time_per_epoch': 55.07
            },
            'YOLOv26': {
                'mAP50': 0.6343,
                'inference_time_ms': 75.63,
                'parameters_millions': 2.41,
                'training_time_per_epoch': 70.13
            }
        }
    
    def create_comparison_chart(self):
        """Create comprehensive comparison chart"""
        print("[*] Creating comparison charts...")
        
        versions = list(self.model_metrics.keys())
        colors = ['#3498db', '#2ecc71', '#e74c3c', '#f39c12']
        
        # Create figure with 4 subplots
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('YOLO Models - Comprehensive Comparison', fontsize=16, fontweight='bold', y=0.995)
        
        # 1. Accuracy (mAP50)
        ax = axes[0, 0]
        mAP50_values = [self.model_metrics[v]['mAP50'] for v in versions]
        bars1 = ax.bar(versions, mAP50_values, color=colors, edgecolor='black', linewidth=1.5)
        ax.set_ylabel('mAP50 Score', fontweight='bold', fontsize=11)
        ax.set_title('1. Accuracy (mAP50) - Higher is Better', fontweight='bold', fontsize=12)
        ax.set_ylim(0.60, 0.68)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add value labels on bars
        for i, (bar, val) in enumerate(zip(bars1, mAP50_values)):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.002,
                   f'{val:.4f}', ha='center', va='bottom', fontweight='bold', fontsize=10)
            # Highlight the best
            if val == max(mAP50_values):
                ax.text(bar.get_x() + bar.get_width()/2., 0.605,
                       'BEST', ha='center', va='bottom', fontweight='bold', fontsize=9, color='green')
        
        # 2. Inference Speed
        ax = axes[0, 1]
        inference_values = [self.model_metrics[v]['inference_time_ms'] for v in versions]
        bars2 = ax.bar(versions, inference_values, color=colors, edgecolor='black', linewidth=1.5)
        ax.set_ylabel('Time (ms)', fontweight='bold', fontsize=11)
        ax.set_title('2. Inference Speed (ms/img) - Lower is Better', fontweight='bold', fontsize=12)
        ax.set_ylim(50, 80)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        for i, (bar, val) in enumerate(zip(bars2, inference_values)):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                   f'{val:.2f}', ha='center', va='bottom', fontweight='bold', fontsize=10)
            if val == min(inference_values):
                ax.text(bar.get_x() + bar.get_width()/2., 52,
                       'FASTEST', ha='center', va='bottom', fontweight='bold', fontsize=9, color='green')
        
        # 3. Model Size
        ax = axes[1, 0]
        params_values = [self.model_metrics[v]['parameters_millions'] for v in versions]
        bars3 = ax.bar(versions, params_values, color=colors, edgecolor='black', linewidth=1.5)
        ax.set_ylabel('Parameters (Millions)', fontweight='bold', fontsize=11)
        ax.set_title('3. Model Size (Parameters) - Lower is Better', fontweight='bold', fontsize=12)
        ax.set_ylim(2.0, 3.5)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        for i, (bar, val) in enumerate(zip(bars3, params_values)):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                   f'{val:.2f}M', ha='center', va='bottom', fontweight='bold', fontsize=10)
            if val == min(params_values):
                ax.text(bar.get_x() + bar.get_width()/2., 2.1,
                       'SMALLEST', ha='center', va='bottom', fontweight='bold', fontsize=9, color='green')
        
        # 4. Training Speed
        ax = axes[1, 1]
        training_values = [self.model_metrics[v]['training_time_per_epoch'] for v in versions]
        bars4 = ax.bar(versions, training_values, color=colors, edgecolor='black', linewidth=1.5)
        ax.set_ylabel('Time (seconds)', fontweight='bold', fontsize=11)
        ax.set_title('4. Training Speed (1 Epoch) - Lower is Better', fontweight='bold', fontsize=12)
        ax.set_ylim(40, 120)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        for i, (bar, val) in enumerate(zip(bars4, training_values)):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 2,
                   f'{val:.2f}s', ha='center', va='bottom', fontweight='bold', fontsize=10)
            if val == min(training_values):
                ax.text(bar.get_x() + bar.get_width()/2., 45,
                       'FASTEST', ha='center', va='bottom', fontweight='bold', fontsize=9, color='green')
        
        # Adjust layout
        plt.tight_layout()
        
        # Save figure
        chart_file = self.results_dir / "metrics_comparison_chart.png"
        plt.savefig(chart_file, dpi=300, bbox_inches='tight')
        print(f"[✓] Comparison chart saved: {chart_file}")
        
        plt.close()
    
    def create_radar_chart(self):
        """Create radar chart for overall comparison"""
        print("[*] Creating radar chart...")
        
        import numpy as np
        
        # Normalize metrics to 0-100 scale
        versions = list(self.model_metrics.keys())
        
        # Calculate normalized scores
        mAP50_values = [self.model_metrics[v]['mAP50'] for v in versions]
        inference_values = [self.model_metrics[v]['inference_time_ms'] for v in versions]
        params_values = [self.model_metrics[v]['parameters_millions'] for v in versions]
        training_values = [self.model_metrics[v]['training_time_per_epoch'] for v in versions]
        
        # Normalize (higher is always better in normalized scale)
        max_mAP = max(mAP50_values)
        accuracy_norm = [(v / max_mAP) * 100 for v in mAP50_values]
        
        min_inference = min(inference_values)
        speed_norm = [(min_inference / v) * 100 for v in inference_values]
        
        min_params = min(params_values)
        size_norm = [(min_params / v) * 100 for v in params_values]
        
        min_training = min(training_values)
        training_norm = [(min_training / v) * 100 for v in training_values]
        
        # Create radar chart
        categories = ['Accuracy', 'Inference Speed', 'Model Size', 'Training Speed']
        angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
        angles += angles[:1]  # Complete the circle
        
        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection='polar'))
        
        colors_radar = ['#3498db', '#2ecc71', '#e74c3c', '#f39c12']
        
        for idx, version in enumerate(versions):
            values = [accuracy_norm[idx], speed_norm[idx], size_norm[idx], training_norm[idx]]
            values += values[:1]  # Complete the circle
            
            ax.plot(angles, values, 'o-', linewidth=2, label=version, 
                   color=colors_radar[idx], markersize=6)
            ax.fill(angles, values, alpha=0.15, color=colors_radar[idx])
        
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories, size=11, fontweight='bold')
        ax.set_ylim(0, 100)
        ax.set_yticks([20, 40, 60, 80, 100])
        ax.set_yticklabels(['20', '40', '60', '80', '100'], size=9)
        ax.grid(True, linestyle='--', alpha=0.7)
        
        plt.title('YOLO Models - Overall Performance Radar\n(All metrics normalized to 0-100)', 
                 fontsize=14, fontweight='bold', pad=20)
        plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1), fontsize=11)
        
        # Save figure
        radar_file = self.results_dir / "metrics_radar_chart.png"
        plt.savefig(radar_file, dpi=300, bbox_inches='tight')
        print(f"[✓] Radar chart saved: {radar_file}")
        
        plt.close()
    
    def create_summary_table_image(self):
        """Create summary table as image"""
        print("[*] Creating summary table image...")
        
        # Data for table
        table_data = [
            ['Metrik', 'YOLOv8', 'YOLOv10', 'YOLOv11', 'YOLOv26'],
            ['Akurasi (mAP50)', '0.6080', '0.6190', '0.6697 ★', '0.6343'],
            ['Kecepatan (ms)', '63.19', '69.54', '59.16 ★', '75.63'],
            ['Parameters (M)', '3.15', '2.30 ★', '2.62', '2.41'],
            ['Training (s)', '54.64 ★', '109.49', '55.07', '70.13']
        ]
        
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 5))
        ax.axis('tight')
        ax.axis('off')
        
        # Create table
        table = ax.table(cellText=table_data, cellLoc='center', loc='center',
                        colWidths=[0.2, 0.15, 0.15, 0.15, 0.15])
        
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1, 2.5)
        
        # Color header row
        for i in range(5):
            table[(0, i)].set_facecolor('#34495e')
            table[(0, i)].set_text_props(weight='bold', color='white')
        
        # Color data rows
        colors = ['#ecf0f1', '#ffffff']
        for i in range(1, 5):
            for j in range(5):
                table[(i, j)].set_facecolor(colors[i % 2])
                if '★' in table_data[i][j]:
                    table[(i, j)].set_facecolor('#f1c40f')
                    table[(i, j)].set_text_props(weight='bold')
        
        plt.title('YOLO Models - Metrics Summary\n(★ = Best in Category)', 
                 fontsize=14, fontweight='bold', pad=20)
        
        # Save figure
        table_file = self.results_dir / "metrics_summary_table.png"
        plt.savefig(table_file, dpi=300, bbox_inches='tight')
        print(f"[✓] Summary table saved: {table_file}")
        
        plt.close()
    
    def run_all(self):
        """Generate all visualizations"""
        print("\n" + "="*70)
        print("GENERATING VISUALIZATION CHARTS")
        print("="*70)
        
        try:
            self.create_comparison_chart()
            self.create_radar_chart()
            self.create_summary_table_image()
            
            print("\n" + "="*70)
            print("✓ ALL VISUALIZATION CHARTS GENERATED SUCCESSFULLY")
            print("="*70)
            print("\nGenerated files:")
            print("  - results/metrics_comparison_chart.png")
            print("  - results/metrics_radar_chart.png")
            print("  - results/metrics_summary_table.png")
            
        except Exception as e:
            print(f"\n[✗] Error generating visualizations: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    visualizer = MetricsVisualizer()
    visualizer.run_all()
