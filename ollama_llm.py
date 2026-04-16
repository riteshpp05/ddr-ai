import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen3-vl:235b-cloud"


def call_ollama(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]


# ------------------ EXTRACTION ------------------

def extract_data(text):
    prompt = f"""
Extract structured inspection data.

STRICT RULES:
- Return ONLY valid JSON
- No explanation
- No extra text
- If missing → "Not Available"

FORMAT:
[
  {{
    "area": "",
    "issue": "",
    "description": "",
    "severity": "",
    "temperature_info": ""
  }}
]

TEXT:
{text}
"""
    return call_ollama(prompt)


# ------------------ MERGING ------------------

def merge_data(inspection, thermal):
    prompt = f"""
Merge these datasets into one.

STRICT RULES:
- Return ONLY valid JSON
- No explanation
- No extra text

INSPECTION:
{inspection}

THERMAL:
{thermal}

Rules:
- Combine logically
- Remove duplicates
- If conflict → include both with note
- If missing → "Not Available"

FORMAT:
[
  {{
    "area": "",
    "issue": "",
    "description": "",
    "severity": "",
    "notes": ""
  }}
]
"""
    return call_ollama(prompt)


# ------------------ FINAL DDR ------------------

def generate_ddr(merged_data, image_mapping):
    prompt = f"""
You are a professional building inspection analyst.

Generate a HIGH-QUALITY Detailed Diagnostic Report (DDR).

STRICT FORMAT:

### Detailed Diagnostic Report (DDR)

**Prepared For:** Client  
**Property Address:** Pune, Maharashtra  
**Inspection Date:** 12 March 2026  
**Report Date:** Today  

---

## 1. Property Issue Summary
- Summarize major issues clearly
- Highlight critical areas
- Mention conflicts

---

## 2. Area-wise Observations

For EACH area:
- Area Name
- Issue
- Description
- If conflict → MUST write: ⚠ Conflict detected
- Image → use mapping below OR "Image Not Available"

IMAGE MAPPING:
{image_mapping}

---

## 3. Probable Root Cause

---

## 4. Severity Assessment
Use table:

| Area | Severity | Reason |

---

## 5. Recommended Actions

---

## 6. Additional Notes

---

## 7. Missing or Unclear Information

---

RULES:
- Do NOT invent data
- Use simple professional language
- Always follow structure
- Always include conflict
- Always include image

DATA:
{merged_data}
"""
    return call_ollama(prompt)