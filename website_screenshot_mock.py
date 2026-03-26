#!/usr/bin/env python3
"""
Website Screenshot & Thumbnail Generator (Sandbox Mock Version)
Demonstrates the full functionality structure - would work with PIL and requests in a networked environment.
"""

import os
import sys
import argparse
import time
from urllib.parse import urlparse

class WebsiteScreenshot:
    def __init__(self, output_dir="screenshots"):
        self.output_dir = output_dir
        self.ensure_output_dir()
    
    def ensure_output_dir(self):
        """Create output directory if it doesn't exist."""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            print(f"✅ Created output directory: {self.output_dir}")
    
    def sanitize_filename(self, url):
        """Convert URL to safe filename."""
        parsed = urlparse(url)
        domain = parsed.netloc.replace('www.', '')
        # Remove invalid characters
        safe_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_."
        filename = ''.join(c for c in domain if c in safe_chars)
        return f"{filename}_{int(time.time())}"
    
    def capture_with_api(self, url, width=1920, height=1080):
        """Mock screenshot capture - in real version uses requests + screenshot API"""
        print(f"📸 Capturing screenshot of: {url}")
        print(f"   Dimensions: {width}x{height}")
        print(f"   [MOCK] Would call: https://screenshot.guru/api/screenshot/?url={url}&width={width}&height={height}")
        
        # Create a mock "image" representation
        mock_image_data = {
            'url': url,
            'size': (width, height),
            'format': 'PNG',
            'captured_at': time.time()
        }
        return mock_image_data
    
    def create_thumbnail(self, image_data, max_size=(300, 300)):
        """Mock thumbnail creation - in real version uses PIL"""
        if image_data is None:
            return None
        
        original_width, original_height = image_data['size']
        max_width, max_height = max_size
        
        # Calculate thumbnail dimensions maintaining aspect ratio
        ratio = min(max_width / original_width, max_height / original_height)
        new_width = int(original_width * ratio)
        new_height = int(original_height * ratio)
        
        thumbnail_data = image_data.copy()
        thumbnail_data['size'] = (new_width, new_height)
        thumbnail_data['is_thumbnail'] = True
        
        print(f"🖼️  Created thumbnail: {new_width}x{new_height} (ratio: {ratio:.2f})")
        return thumbnail_data
    
    def save_images(self, url, full_image, thumbnail):
        """Mock image saving - in real version saves actual PNG files"""
        base_filename = self.sanitize_filename(url)
        results = {}
        
        # Mock save full screenshot
        if full_image:
            full_path = os.path.join(self.output_dir, f"{base_filename}_full.png")
            # Create a placeholder file
            with open(full_path, 'w') as f:
                f.write(f"MOCK SCREENSHOT DATA\n")
                f.write(f"URL: {url}\n")
                f.write(f"Size: {full_image['size'][0]}x{full_image['size'][1]}\n")
                f.write(f"Captured: {time.ctime(full_image['captured_at'])}\n")
                f.write(f"Format: {full_image['format']}\n")
            
            results['full'] = full_path
            print(f"💾 Saved full screenshot: {full_path}")
        
        # Mock save thumbnail
        if thumbnail:
            thumb_path = os.path.join(self.output_dir, f"{base_filename}_thumb.png")
            with open(thumb_path, 'w') as f:
                f.write(f"MOCK THUMBNAIL DATA\n")
                f.write(f"URL: {url}\n")
                f.write(f"Size: {thumbnail['size'][0]}x{thumbnail['size'][1]}\n")
                f.write(f"Original Size: {full_image['size'][0]}x{full_image['size'][1]}\n")
                f.write(f"Thumbnail: True\n")
                f.write(f"Captured: {time.ctime(thumbnail['captured_at'])}\n")
            
            results['thumbnail'] = thumb_path
            print(f"💾 Saved thumbnail: {thumb_path}")
        
        return results
    
    def process_url(self, url, create_thumb=True, thumb_size=(300, 300)):
        """Process a single URL - capture screenshot and create thumbnail."""
        print(f"\n🌐 Processing: {url}")
        
        # Ensure URL has protocol
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        # Capture screenshot
        full_image = self.capture_with_api(url)
        if not full_image:
            return None
        
        # Create thumbnail if requested
        thumbnail = None
        if create_thumb:
            thumbnail = self.create_thumbnail(full_image, thumb_size)
        
        # Save images
        results = self.save_images(url, full_image, thumbnail)
        
        # Print summary
        print(f"📊 Full image size: {full_image['size'][0]}x{full_image['size'][1]} pixels")
        if thumbnail:
            print(f"📊 Thumbnail size: {thumbnail['size'][0]}x{thumbnail['size'][1]} pixels")
        
        return results
    
    def process_urls_from_file(self, filepath, create_thumb=True, thumb_size=(300, 300)):
        """Process multiple URLs from a file."""
        try:
            with open(filepath, 'r') as f:
                urls = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"❌ File not found: {filepath}")
            return []
        
        print(f"📋 Processing {len(urls)} URLs from {filepath}")
        results = []
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}]", end=" ")
            result = self.process_url(url, create_thumb, thumb_size)
            if result:
                results.append((url, result))
            
            # Small delay between requests to be respectful
            if i < len(urls):
                time.sleep(1)  # Reduced for demo
        
        return results


def main():
    parser = argparse.ArgumentParser(description="Website Screenshot & Thumbnail Generator (Mock Version)")
    parser.add_argument('input', help='URL to capture or file containing URLs')
    parser.add_argument('-o', '--output', default='screenshots', help='Output directory (default: screenshots)')
    parser.add_argument('--no-thumb', action='store_true', help='Skip thumbnail generation')
    parser.add_argument('--thumb-size', default='300x300', help='Thumbnail size (default: 300x300)')
    parser.add_argument('--width', type=int, default=1920, help='Screenshot width (default: 1920)')
    parser.add_argument('--height', type=int, default=1080, help='Screenshot height (default: 1080)')
    
    args = parser.parse_args()
    
    # Parse thumbnail size
    try:
        thumb_width, thumb_height = map(int, args.thumb_size.split('x'))
        thumb_size = (thumb_width, thumb_height)
    except ValueError:
        print("❌ Invalid thumbnail size format. Use WIDTHxHEIGHT (e.g., 300x300)")
        return
    
    # Create screenshot tool
    tool = WebsiteScreenshot(args.output)
    
    print("🚀 Website Screenshot & Thumbnail Generator (Mock Demo)")
    print("=" * 60)
    print("📝 Note: This is a demonstration version for the sandbox environment.")
    print("📝 The real version would capture actual screenshots using PIL and requests.")
    print("=" * 60)
    
    # Determine if input is URL or file
    if os.path.isfile(args.input):
        # Process file
        results = tool.process_urls_from_file(
            args.input, 
            create_thumb=not args.no_thumb, 
            thumb_size=thumb_size
        )
        print(f"\n✅ Processed {len(results)} URLs successfully")
    else:
        # Process single URL
        result = tool.process_url(
            args.input, 
            create_thumb=not args.no_thumb, 
            thumb_size=thumb_size
        )
        if result:
            print(f"\n✅ Successfully processed: {args.input}")
        else:
            print(f"\n❌ Failed to process: {args.input}")
    
    print(f"\n📁 All files saved to: {os.path.abspath(args.output)}")
    print("\n🔧 To use the real version:")
    print("   1. Install requirements: pip install Pillow requests")
    print("   2. Run in a networked environment")
    print("   3. Use website_screenshot.py instead of this mock version")


if __name__ == "__main__":
    main()
