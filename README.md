# DDR AI System

## Overview
This project builds an AI pipeline that converts inspection and thermal reports into a structured Detailed Diagnostic Report (DDR).

## Features
- PDF parsing (text + images)
- Structured data extraction
- Data merging with conflict detection
- Missing data handling
- Client-ready DDR generation

## Tech Stack
- Python
- Ollama (qwen3-vl)
- PyMuPDF

## How to Run
1. Install dependencies
2. Run: ollama serve
3. Run: python app.py

## Output
Generated DDR report in /outputs folder