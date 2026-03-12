import subprocess
import sys


def run_script(script_path: str):
    print(f"Running {script_path}...")
    result = subprocess.run([sys.executable, script_path], check=True)
    return result.returncode


def main():
    run_script("scripts/parse_map_page.py")
    run_script("scripts/parse_comps_page.py")
    print("Data refresh complete.")


if __name__ == "__main__":
    main()