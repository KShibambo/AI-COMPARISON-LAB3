# test_llm.py
print("Testing imports...")

try:
    import transformers
    print("✓ Transformers imported successfully")
    print(f"  Version: {transformers.__version__}")
except Exception as e:
    print(f"✗ Transformers import failed: {e}")

try:
    import torch
    print("✓ Torch imported successfully")
    print(f"  Version: {torch.__version__}")
except Exception as e:
    print(f"✗ Torch import failed: {e}")

print("\nAll tests complete!")