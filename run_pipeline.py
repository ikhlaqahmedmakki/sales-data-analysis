import subprocess
import sys
import os

def run_step(description, cmd):
    print(f"\n[STEP] {description}")
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"[ERROR] Step failed: {description}")
        sys.exit(result.returncode)
    print(f"[SUCCESS] {description}")

def main():
    print("Starting Sales Data Analysis Pipeline...")
    
    run_step("Generate Synthetic Dataset", "python scripts/generate_data.py")
    run_step("Run Cleaning Pipeline", "python src/clean.py")
    run_step("Validate Cleaned Dataset", "python src/validate.py")
    run_step("Load Database", "python src/load_db.py")
    run_step("Run SQL Analysis Queries", "python src/analyze.py")
    run_step("Generate Visualization Charts", "python src/visualize.py")
    
    print("\nPipeline completed successfully end-to-end!")

if __name__ == '__main__':
    main()
