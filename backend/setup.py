import subprocess
import sys
import os
from pathlib import Path

def run_command(command):
    """Run a command and print output"""
    print(f"\n🚀 Running: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print("⚠️ Stderr:", result.stderr)
    return result.returncode == 0

def main():
    print("🏆 Premier League Predictor Setup")
    print("=" * 40)
    
    # Step 1: Check if data directory exists
    data_dir = Path("data")
    if not data_dir.exists():
        data_dir.mkdir()
        print("✅ Created data directory")
    
    # Step 2: Check for CSV files
    csv_files = list(data_dir.glob("*.csv"))
    if not csv_files:
        print("\n⚠️ No CSV files found in data directory!")
        print("Please add your EPL CSV files to the 'data' folder.")
        print("Expected files: EPL_2016_2017.csv through EPL_2024_2025.csv")
        response = input("\nContinue anyway? (y/n): ")
        if response.lower() != 'y':
            return
    
    # Step 3: Generate team stats
    print("\n📊 Generating team statistics...")
    if not run_command("python generate_team_stats.py"):
        print("❌ Failed to generate team stats")
        return
    
    # Step 4: Retrain model with current versions
    print("\n🤖 Retraining model with current package versions...")
    if not run_command("python retrain_model_fixed.py"):
        print("❌ Failed to retrain model")
        return
    
    # Step 5: Test the API
    print("\n✅ Setup complete!")
    print("\nTo start the server:")
    print("  python run.py")
    print("\nTo test the API:")
    print("  python test_api.py")

if __name__ == "__main__":
    main()