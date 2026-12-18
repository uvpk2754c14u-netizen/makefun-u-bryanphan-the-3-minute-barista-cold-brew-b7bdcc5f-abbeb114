import subprocess
import sys

# Run the unittest module
proc = subprocess.run(
    [sys.executable, "-m", "unittest", "test_main", "-v"],
    cwd="C:/Users/kz998/Desktop/MakeFun4B/work/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/bot",
    capture_output=True,
    text=True,
)

print("STDOUT:", proc.stdout)
print("STDERR:", proc.stderr)
print("Return code:", proc.returncode)