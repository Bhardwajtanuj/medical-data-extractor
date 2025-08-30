import pdfplumber
import re
import pandas as pd

def extract_medical_data(pdf_path):
    records = []
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()
            if not text:
                continue

            name = re.search(r"(Name|Patient Name)[:\- ]+([A-Za-z ]+)", text)
            age = re.search(r"Age[:\- ]+(\d+)", text)
            gender = re.search(r"Gender[:\- ]+(Male|Female|Other)", text, re.IGNORECASE)
            diagnosis = re.search(r"(Diagnosis|Disease)[:\- ]+(.+)", text)
            prescription = re.search(r"(Prescription|Medicines|Medication)[:\- ]+(.+)", text)
            tests = re.search(r"(Test Results|Lab Results|Investigations)[:\- ]+(.+)", text)
            doctor = re.search(r"(Doctor|Physician)[:\- ]+([A-Za-z .]+)", text)

            record = {
                "Page": page_num,
                "Name": name.group(2).strip() if name else None,
                "Age": age.group(1).strip() if age else None,
                "Gender": gender.group(1).capitalize() if gender else None,
                "Diagnosis": diagnosis.group(2).strip() if diagnosis else None,
                "Prescription": prescription.group(2).strip() if prescription else None,
                "Test Results": tests.group(2).strip() if tests else None,
                "Doctor": doctor.group(2).strip() if doctor else None,
            }
            records.append(record)
    return pd.DataFrame(records)


if __name__ == "__main__":
    pdf_file = "medical_report.pdf"
    print(f"Extracting data from {pdf_file} ...")

    df = extract_medical_data(pdf_file)

    if not df.empty:
        print("\nExtracted Data:\n", df)
        output_file = "extracted_medical_data.xlsx"
        df.to_excel(output_file, index=False)
        print(f"\nSaved to {output_file}")
    else:
        print("No data found in the PDF.")
