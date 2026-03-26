# Website Screenshot & Thumbnail Generator

A Python tool to capture full-page screenshots of websites and generate thumbnails automatically.

## Features

- 📸 **Full-page Screenshots**: Capture complete website screenshots
- 🖼️ **Thumbnail Generation**: Automatically create thumbnails from screenshots
- 📁 **Batch Processing**: Process multiple URLs from a file
- 🛠️ **Customizable**: Adjust screenshot dimensions and thumbnail sizes
- 🌐 **No API Keys**: Uses free screenshot services
- 💾 **Smart Naming**: Auto-generates safe filenames from URLs

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Single URL
```bash
python website_screenshot.py https://example.com
```

### Multiple URLs from file
```bash
python website_screenshot.py demo_urls.txt
```

### Custom Options
```bash
# Skip thumbnails
python website_screenshot.py https://example.com --no-thumb

# Custom thumbnail size
python website_screenshot.py https://example.com --thumb-size 500x500

# Custom output directory
python website_screenshot.py https://example.com -o my_screenshots

# Custom screenshot dimensions
python website_screenshot.py https://example.com --width 1366 --height 768
```

## File Structure

After running, you'll get:
```
screenshots/
├── example_com_1234567890_full.png     # Full screenshot
└── example_com_1234567890_thumb.png    # Thumbnail
```

## Examples

1. **Single Website**: `python website_screenshot.py https://python.org`
2. **Batch Processing**: `python website_screenshot.py demo_urls.txt`
3. **Large Thumbnails**: `python website_screenshot.py https://github.com --thumb-size 600x600`

## Features in Detail

- **Smart URL Handling**: Automatically adds https:// if missing
- **Safe Filenames**: Converts URLs to filesystem-safe names with timestamps
- **Error Handling**: Graceful handling of failed requests
- **Respectful Delays**: Adds delays between batch requests
- **Image Optimization**: Optimized PNG saving for smaller file sizes

## Use Cases

- 📊 **Web Development**: Quick visual testing across different sites
- 🎨 **Design Reference**: Collect website design examples
- 📋 **Documentation**: Visual documentation of web applications
- 🔍 **Monitoring**: Regular visual checks of websites
- 📱 **Portfolio**: Create thumbnails for web project galleries

## Notes

- Uses screenshot.guru free API (no registration required)
- Respects rate limits with automatic delays
- Works with any publicly accessible website
- Thumbnail quality optimized for web use
