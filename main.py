# You can convert multiple images into a singl pdf file using the below code. Install the package
# pip install "fpdf2"

# create the pdf form images.

import os
from fpdf import FPDF

# Folder shown in your screenshot
folder_path = "/home/hrh/Downloads/Wallpaper"

# Supported image extensions
valid_extensions = (".jpg", ".jpeg", ".png")

# Build imagelist: all image files in that folder, with full paths
imagelist = [
    os.path.join(folder_path, f)
    for f in sorted(os.listdir(folder_path))
    if f.lower().endswith(valid_extensions)
]

if not imagelist:
    print(f"No images found in {folder_path}")
else:
    pdf = FPDF()
    for image in imagelist:
        pdf.add_page()
        pdf.image(image, x=10, y=10, w=180, h=180)  # Adjust the dimensions as needed
    pdf.output("/home/hrh/Downloads/Wallpaper/output.pdf", "F")
    print(f"PDF created with {len(imagelist)} images: output.pdf")