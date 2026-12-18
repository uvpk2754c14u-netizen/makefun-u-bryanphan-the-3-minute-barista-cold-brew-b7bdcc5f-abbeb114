import sys
sys.path.insert(0, '.')

# Import main function
import importlib.util
spec = importlib.util.spec_from_file_location("main", "main.py")
main_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main_module)

# Run main
main_module.main()

# Now verify the output
with open("/output/entry.txt", "r", encoding="utf-8") as f:
    content = f.read()

expected = "100g coarse coffee (sea-salt grind) + 800g cold water in jar; stir 10s, steep 16h room temp. Filter twice. Dilute 1:2 with water/milk. Secret: pinch of salt kills bitterness"

if content == expected and not content.endswith("\n"):
    print("SUCCESS: Output matches exactly with no trailing newline")
else:
    print("FAILURE: Output does not match")
    if content != expected:
        print(f"Expected: {repr(expected)}")
        print(f"Got: {repr(content)}")
    if content.endswith("\n"):
        print("FAILURE: Trailing newline detected")