"""
Master script untuk menjalankan semua steps perbandingan YOLO secara otomatis
"""

import subprocess
import sys
import time
from pathlib import Path

class YOLOComparisonRunner:
    def __init__(self):
        self.project_dir = Path(__file__).parent
        self.steps = [
            {
                'name': 'Setup Requirements',
                'script': '1_setup_requirements.py',
                'description': 'Install framework dan dependencies'
            },
            {
                'name': 'Prepare Test Images',
                'script': '2_download_sample_images.py',
                'description': 'Download/create 20 test images'
            },
            {
                'name': 'Run YOLO Comparison',
                'script': '3_yolo_comparison.py',
                'description': 'Inference pada 20 images dengan 4 YOLO versions'
            },
            {
                'name': 'Generate Analysis Report',
                'script': '4_analysis_report.py',
                'description': 'Generate detailed analysis & recommendations'
            },
            {
                'name': 'Generate Metrics Report',
                'script': '5_metrics_generator.py',
                'description': 'Generate metrics comparison table & detailed analysis'
            }
        ]
    
    def print_header(self):
        """Print header"""
        print("\n" + "=" * 80)
        print(" " * 15 + "YOLO MODELS COMPARISON - AUTOMATED RUNNER")
        print("=" * 80)
        print("\nProject Directory:", self.project_dir)
        print("\nSteps to execute:")
        for i, step in enumerate(self.steps, 1):
            print(f"  {i}. {step['name']:<30} - {step['description']}")
        print("\n" + "=" * 80)
    
    def run_step(self, step_num, step_info):
        """Run individual step"""
        script_path = self.project_dir / step_info['script']
        
        print(f"\n{'='*80}")
        print(f"STEP {step_num}/{len(self.steps)}: {step_info['name']}")
        print(f"{'='*80}")
        print(f"Running: {step_info['script']}")
        print(f"Description: {step_info['description']}")
        print("-" * 80)
        
        if not script_path.exists():
            print(f"[✗] ERROR: Script not found at {script_path}")
            return False
        
        try:
            # Run the script
            result = subprocess.run(
                [sys.executable, str(script_path)],
                cwd=str(self.project_dir),
                capture_output=False
            )
            
            if result.returncode == 0:
                print(f"\n[✓] {step_info['name']} completed successfully!")
                return True
            else:
                print(f"\n[✗] {step_info['name']} failed with return code {result.returncode}")
                return False
                
        except Exception as e:
            print(f"\n[✗] Error running {step_info['script']}: {e}")
            return False
    
    def run_all(self):
        """Run all steps"""
        self.print_header()
        
        start_time = time.time()
        completed_steps = 0
        failed_steps = []
        
        for step_num, step_info in enumerate(self.steps, 1):
            try:
                success = self.run_step(step_num, step_info)
                
                if success:
                    completed_steps += 1
                    # Add small delay between steps
                    if step_num < len(self.steps):
                        print(f"\nWaiting 2 seconds before next step...")
                        time.sleep(2)
                else:
                    failed_steps.append(step_info['name'])
                    print(f"\n[!] Continue to next step despite error? (Y/n)")
                    response = input().strip().lower()
                    if response == 'n':
                        break
                        
            except KeyboardInterrupt:
                print(f"\n[!] Execution interrupted by user at step {step_num}")
                break
            except Exception as e:
                print(f"\n[✗] Unexpected error at step {step_num}: {e}")
                failed_steps.append(step_info['name'])
        
        # Print summary
        total_time = time.time() - start_time
        self.print_summary(completed_steps, failed_steps, total_time)
    
    def print_summary(self, completed, failed, total_time):
        """Print execution summary"""
        print("\n" + "=" * 80)
        print("EXECUTION SUMMARY")
        print("=" * 80)
        
        print(f"\nTotal Steps: {len(self.steps)}")
        print(f"Completed: {completed}")
        print(f"Failed: {len(failed)}")
        print(f"Total Time: {total_time/60:.1f} minutes")
        
        if failed:
            print(f"\nFailed Steps:")
            for step in failed:
                print(f"  - {step}")
        
        print(f"\n{'='*80}")
        
        if len(failed) == 0:
            print("✅ ALL STEPS COMPLETED SUCCESSFULLY!")
            print("\n📊 OUTPUT FILES:")
            print("  - results/comparison_results.json (metrics)")
            print("  - results/comparison_visualization.png (charts)")
            print("  - results/analysis_report.md (detailed report)")
            print("  - results/complete_metrics_report.md (metrics table & analysis)")
            print("  - results/metrics_comparison.json (metrics data)")
            print("  - results/YOLOv8/ (inference results)")
            print("  - results/YOLOv10/ (inference results)")
            print("  - results/YOLOv11/ (inference results)")
            print("  - results/YOLOv26/ (inference results)")
        else:
            print(f"⚠️  EXECUTION COMPLETED WITH {len(failed)} ERROR(S)")
            print("\nPlease review the errors above and retry if needed.")
        
        print("=" * 80 + "\n")

def main():
    """Main execution"""
    try:
        runner = YOLOComparisonRunner()
        
        # Check if want to continue from specific step
        print("\nPress ENTER to start or 'q' to quit: ", end='')
        response = input().strip().lower()
        
        if response == 'q':
            print("Execution cancelled.")
            return
        
        # Run all steps
        runner.run_all()
        
    except KeyboardInterrupt:
        print("\n\nExecution interrupted by user.")
    except Exception as e:
        print(f"\nFatal error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
