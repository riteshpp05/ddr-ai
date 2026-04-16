from parser import extract_pdf_content
from ollama_llm import extract_data, merge_data, generate_ddr
from utils import safe_json_parse
import os

# ------------------ CONFIG ------------------

INSPECTION_PATH = "data/inspection.pdf"
THERMAL_PATH = "data/thermal.pdf"

INSPECTION_IMG_DIR = "outputs/images/inspection"
THERMAL_IMG_DIR = "outputs/images/thermal"

MAX_RETRIES = 2


# ------------------ RETRY FUNCTION ------------------

def retry_extraction(text, label):
    for attempt in range(MAX_RETRIES):
        print(f"🔄 Extracting {label} (Attempt {attempt+1})...")
        raw = extract_data(text)
        parsed = safe_json_parse(raw)

        if parsed is not None and "error" not in parsed:
            return parsed

    print(f"❌ Failed to extract valid JSON for {label}")
    return None


def retry_merge(inspection_data, thermal_data):
    for attempt in range(MAX_RETRIES):
        print(f"🔄 Merging data (Attempt {attempt+1})...")
        raw = merge_data(inspection_data, thermal_data)
        parsed = safe_json_parse(raw)

        if parsed is not None and "error" not in parsed:
            return parsed

    print("❌ Failed to merge data properly")
    return None


# ------------------ MAIN PIPELINE ------------------

def main():

    print("📄 Step 1: Parsing PDFs...")
    inspection_text, inspection_images = extract_pdf_content(
        INSPECTION_PATH, INSPECTION_IMG_DIR
    )

    thermal_text, thermal_images = extract_pdf_content(
        THERMAL_PATH, THERMAL_IMG_DIR
    )

    # Join text
    inspection_text_combined = "\n".join(inspection_text)
    thermal_text_combined = "\n".join(thermal_text)

    print("🧠 Step 2: Extracting structured data...")
    inspection_data = retry_extraction(inspection_text_combined, "Inspection Report")
    thermal_data = retry_extraction(thermal_text_combined, "Thermal Report")

    if inspection_data is None or thermal_data is None:
        print("❌ Extraction failed. Exiting...")
        return

    print("🔀 Step 3: Merging data...")
    merged_data = retry_merge(inspection_data, thermal_data)

    if merged_data is None:
        print("❌ Merge failed. Exiting...")
        return

    print("🖼️ Step 4: Preparing images...")
    all_images = inspection_images + thermal_images

    print("📝 Step 5: Generating DDR report...")
    ddr_report = generate_ddr(merged_data, all_images)

    print("💾 Step 6: Saving output...")
    os.makedirs("outputs", exist_ok=True)

    output_path = "outputs/ddr_report.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ddr_report)

    print("✅ DDR Report Generated Successfully!")
    print(f"📂 Output saved at: {output_path}")


# ------------------ RUN ------------------

if __name__ == "__main__":
    main()