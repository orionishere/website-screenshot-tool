#!/usr/bin/env python3
"""
Website Screenshot & Thumbnail Generator
A tool to capture full-page screenshots and create thumbnails from websites.
"""

import os
import sys
import argparse
from urllib.parse import urlparse
from PIL import Image
import requests
from io import BytesIO
import time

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
        """
        Capture screenshot using screenshot.guru free API
        (No API key required for basic usage)
        """
        print(f"📸 Capturing screenshot of: {url}")
        
        # Using screenshot.guru free service
        api_url = f"https://screenshot.guru/api/screenshot/?url={url}&width={width}&height={height}"
        
        try:
            response = requests.get(api_url, timeout=30)
            if response.status_code == 200:
                return Image.open(BytesIO(response.content))
            else:
                print(f"❌ API request failed: {response.status_code}")
                return None
        except Exception as e:
            print(f"❌ Error capturing screenshot: {e}")
            return None
    
    def create_thumbnail(self, image, max_size=(300, 300)):
        """Create thumbnail from image."""
        if image is None:
            return None
        
        thumbnail = image.copy()
        thumbnail.thumbnail(max_size, Image.Resampling.LANCZOS)
        return thumbnail
    
    def save_images(self, url, full_image, thumbnail):
        """Save both full screenshot and thumbnail."""
        base_filename = self.sanitize_filename(url)
        
        results = {}
        
        # Save full screenshot
        if full_image:
            full_path = os.path.join(self.output_dir, f"{base_filename}_full.png")
            full_image.save(full_path, "PNG", optimize=True)
            results['full'] = full_path
            print(f"💾 Saved full screenshot: {full_path}")
        
        # Save thumbnail
        if thumbnail:
            thumb_path = os.path.join(self.output_dir, f"{base_filename}_thumb.png")
            thumbnail.save(thumb_path, "PNG", optimize=True)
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
        if full_image:
            print(f"📊 Full image size: {full_image.size[0]}x{full_image.size[1]} pixels")
        if thumbnail:
            print(f"📊 Thumbnail size: {thumbnail.size[0]}x{thumbnail.size[1]} pixels")
        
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
                time.sleep(2)
        
        return results


def main():
    parser = argparse.ArgumentParser(description="Website Screenshot & Thumbnail Generator")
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
    
    print("🚀 Website Screenshot & Thumbnail Generator")
    print("=" * 50)
    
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


if __name__ == "__main__":
    main()
