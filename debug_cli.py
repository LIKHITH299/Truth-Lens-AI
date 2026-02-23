import subprocess
import sys

def run_and_save(command, output_file):
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, encoding='utf-8')
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"STDOUT:\n{result.stdout}\n")
            f.write(f"STDERR:\n{result.stderr}\n")
            f.write(f"EXIT CODE: {result.returncode}\n")
    except Exception as e:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"EXCEPTION: {str(e)}\n")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python debug_cli.py \"command\" output_file")
    else:
        run_and_save(sys.argv[1], sys.argv[2])
