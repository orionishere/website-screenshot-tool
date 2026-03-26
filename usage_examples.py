#!/usr/bin/env python3
"""
Usage Examples for Website Screenshot Tool
Demonstrates various ways to use the screenshot generator.
"""

import os
import subprocess

def run_example(description, command):
    print(f"\n{'='*60}")
    print(f"📖 {description}")
    print(f"💻 Command: {command}")
    print(f"{'='*60}")
    
    # Run the command
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)

def main():
    print("🚀 Website Screenshot Tool - Usage Examples")
    print("This demonstrates the various ways to use the screenshot generator.")
    
    # Example 1: Single URL
    run_example(
        "Example 1: Single URL with default settings",
        "python3 website_screenshot_mock.py https://docs.python.org"
    )
    
    # Example 2: Skip thumbnails
    run_example(
        "Example 2: Skip thumbnail generation",
        "python3 website_screenshot_mock.py https://www.github.com --no-thumb"
    )
    
    # Example 3: Custom thumbnail size
    run_example(
        "Example 3: Custom thumbnail size (600x600)",
        "python3 website_screenshot_mock.py https://stackoverflow.com --thumb-size 600x600"
    )
    
    # Example 4: Custom output directory
    run_example(
        "Example 4: Custom output directory",
        "python3 website_screenshot_mock.py https://news.ycombinator.com -o my_custom_screenshots"
    )
    
    # Example 5: Custom screenshot dimensions
    run_example(
        "Example 5: Mobile-sized screenshot (375x812)",
        "python3 website_screenshot_mock.py https://python.org --width 375 --height 812 --thumb-size 150x150"
    )
    
    print(f"\n{'='*60}")
    print("📁 Check the created directories:")
    print("   - screenshots/")
    print("   - my_custom_screenshots/")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
