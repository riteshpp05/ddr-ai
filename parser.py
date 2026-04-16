import fitz
import os

def extract_pdf_content(pdf_path, image_dir):
    doc = fitz.open(pdf_path)
    texts = []
    images = []

    os.makedirs(image_dir, exist_ok=True)

    for i, page in enumerate(doc):
        texts.append(page.get_text())

        for j, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base = doc.extract_image(xref)
            img_bytes = base["image"]

            img_path = f"{image_dir}/p{i}_img{j}.png"
            with open(img_path, "wb") as f:
                f.write(img_bytes)

            images.append({
                "page": i,
                "path": img_path
            })

    return texts, images