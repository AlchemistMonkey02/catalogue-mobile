import os
from pypdf import PdfReader

reader = PdfReader('reference-catalogue.pdf')
out_dir = r'ecommerce-product-catalog-main\client\public\assets\reference'
os.makedirs(out_dir, exist_ok=True)

extracted = []
for i, page in enumerate(reader.pages):
    for j, img in enumerate(page.images):
        ext = os.path.splitext(img.name)[1]
        if not ext:
            ext = '.png'
        filename = f'p{i+1}_{j+1}{ext}'
        filepath = os.path.join(out_dir, filename)
        with open(filepath, 'wb') as f:
            f.write(img.data)
        extracted.append(filename)

print(f"Extracted {len(extracted)} images successfully!")
