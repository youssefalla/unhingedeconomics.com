import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# We want to replace the <img> tag right after <div class="container"> in the hero section
pattern = r'(<!-- HERO -->\s*<section class="hero">\s*<div class="container">\s*)<img src="data:image/png;base64,[^"]+"[^>]*>'

# Replace it with the new logo and center it, making it large.
# The hero text is centered naturally, but let's make sure the logo is styled accordingly.
replacement = r'\1<img src="download.png" alt="Unhinged Economics Hero Logo" style="display: block; margin: 0 auto 20px auto; max-width: 100%; height: auto; width: 400px; object-fit: contain;">'

new_content = re.sub(pattern, replacement, content, count=1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Replacement complete.")
