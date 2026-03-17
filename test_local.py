import sys
import os

# Add directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from server import get_system_metrics, list_files

print("=== MCP Tool Verification ===")
print("\n1. Testing system metrics:")
print(get_system_metrics())

print("\n2. Testing file list (current directory):")
print(list_files("."))
