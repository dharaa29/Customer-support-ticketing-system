import subprocess
import webbrowser
import os
import sys
import time

def run_project():
    # 1. Set up Environment Path
    # This tells Python to look in the current folder for the 'backend' module
    project_root = os.getcwd()
    env = os.environ.copy()
    env["PYTHONPATH"] = project_root

    print("\n" + "="*50)
    print("STEP 1: RUNNING AUTOMATED TESTS")
    print("="*50)
    
    # We run pytest. If it fails, we show a warning but offer to continue
    test_proc = subprocess.run(
        [sys.executable, "-m", "pytest", "backend/test_main.py"], 
        env=env
    )

    if test_proc.returncode != 0:
        print("\n[!] Tests encountered an issue or found 0 tests.")
        print("[!] Check if backend/test_main.py is saved correctly.")
        choice = input("\nDo you want to start the server anyway? (y/n): ")
        if choice.lower() != 'y':
            return

    print("\n" + "="*50)
    print("STEP 2: STARTING BACKEND & UI")
    print("="*50)

    # 2. Open the Browser to the frontend
    ui_path = "file://" + os.path.realpath("frontend/index.html")
    print(f"Opening: {ui_path}")
    webbrowser.open(ui_path)

    # 3. Start the FastAPI Server
    # We use 'backend.main:app' because main.py is inside the backend folder
    try:
        subprocess.run(
            ["uvicorn", "backend.main:app", "--reload", "--port", "8081"], 
            env=env
        )
    except KeyboardInterrupt:
        print("\nSystem stopped by user.")

if __name__ == "__main__":
    run_project()