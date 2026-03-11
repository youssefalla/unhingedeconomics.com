import re
with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the base64 logo with the new image
new_content = re.sub(
    r'<div class="logo"><img src="data:image/png;base64,[^"]+"[^>]*></div>',
    '<div class="logo"><img src="download.png" alt="Unhinged Economics Logo" style="height: 36px; object-fit: contain;"></div>',
    content
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)
