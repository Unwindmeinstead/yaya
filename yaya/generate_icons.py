#!/usr/bin/env python3
"""
Generate Yagya app icons from SVG
Run this script if you need PNG versions of the icons for the PWA manifest
"""

# Option 1: Convert using Inkscape (if installed)
# inkscape icon-192.svg --export-png=icon-192.png --export-width=192
# inkscape icon-192.svg --export-png=icon-512.png --export-width=512

# Option 2: Convert using cairosvg (pip install cairosvg)
# import cairosvg
# cairosvg.svg2png(url="icon-192.svg", write_to="icon-192.png", output_width=192)
# cairosvg.svg2png(url="icon-192.svg", write_to="icon-512.png", output_width=512)

# Option 3: Use an online converter
# Visit https://svgtopng.com/ and upload icon-192.svg
# Resize to 192x192 and 512x512

print("See comments above for icon conversion options")
print("The SVG file works directly in modern browsers")
print("For App Store submission, convert to PNG using Inkscape or cairosvg")
