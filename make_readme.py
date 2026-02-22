import os

image_dir = "images"
readme_path = "README.md"
marker = "\n\n---\n\n# Wallpaper Collection"

if not os.path.exists(image_dir):
    print(f"Folder '{image_dir}' does not exist!")
    exit(1)

images = [
    f for f in os.listdir(image_dir)
    if os.path.isfile(os.path.join(image_dir, f)) and f.lower() != "readme.md"
]
images.sort(key=lambda x: x.lower())

# Read existing content, or start fresh if no README yet
if os.path.exists(readme_path):
    with open(readme_path, "r", encoding="utf-8") as f:
        content = f.read()
else:
    content = ""

# Strip any previous wallpaper section
if marker in content:
    content = content[:content.index(marker)]

# Build new section
new_section = f"{marker}\n\nA preview of all wallpapers in this repository.\n\n"
for img in images:
    new_section += f"![{img}](<images/{img}>)  \n"
    new_section += f"[Download {img}](<images/{img}>)\n\n"

with open(readme_path, "w", encoding="utf-8") as f:
    f.write(content + new_section)

print(f"✅ Updated wallpaper section in {readme_path}, {len(images)} images included.")
