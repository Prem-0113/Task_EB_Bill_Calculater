"EB-calculator with console output and PDF invoice generation."

import os
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

APP_DIR = Path(__file__).resolve().parent
INVOICES_DIR = APP_DIR / "invoices"

# Mock database: service_number -> {consumer_name, units_consumed}
MOCK_DATABASE = {
    "SN1001": {"consumer_name": "Prem", "units_consumed": 85},
    "SN1002": {"consumer_name": "Ashwin", "units_consumed": 150},
    "SN1003": {"consumer_name": "Bala", "units_consumed": 245},
    "SN1004": {"consumer_name": "Vishva", "units_consumed": 320},
    "SN1005": {"consumer_name": "Hari", "units_consumed": 42},
    
}


def calculate_bill(units: int) -> float:
    """Calculate total bill using slab-based rates."""
    if units <= 0:
        return 0.0

    bill = 0.0
    remaining = units

    slab1 = min(remaining, 100)
    bill += slab1 * 5
    remaining -= slab1

    if remaining > 0:
        slab2 = min(remaining, 100)
        bill += slab2 * 7
        remaining -= slab2

    if remaining > 0:
        bill += remaining * 10

    return bill


def generate_invoice(
    service_number: str,
    consumer_name: str,
    units_consumed: int,
    total_bill: float,
) -> str:
    """Generate PDF invoice and return the saved file path."""
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "EB BILL INVOICE", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

    pdf.ln(8)
    pdf.set_font("Helvetica", size=12)

    details = [
        ("Service Number", service_number),
        ("Consumer Name", consumer_name),
        ("Units Consumed", str(units_consumed)),
        ("Total Bill Amount", f"Rs {total_bill:.2f}"),
    ]

    for label, value in details:
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(55, 10, f"{label}:", border=0)
        pdf.set_font("Helvetica", size=12)
        pdf.cell(0, 10, value, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    INVOICES_DIR.mkdir(exist_ok=True)
    filepath = INVOICES_DIR / f"EB_Bill_{service_number}.pdf"
    pdf.output(str(filepath))
    return str(filepath)


def main() -> None:
    """Run the EB bill calculator application."""
    print("=" * 40)
    print("   Electricity Bill Calculator")
    print("=" * 40)

    service_number = input("\nEnter Service Number: ").strip().upper()

    if service_number not in MOCK_DATABASE:
        print(f"\nError: Service number '{service_number}' is not valid.")
        print("Please check the number and try again.")
        return

    record = MOCK_DATABASE[service_number]
    consumer_name = record["consumer_name"]
    units_consumed = record["units_consumed"]
    total_bill = calculate_bill(units_consumed)

    print("\n--- Bill Details ---")
    print(f"Consumer Name     : {consumer_name}")
    print(f"Units Consumed    : {units_consumed}")
    print(f"Total Bill Amount : Rs {total_bill:.2f}")

    pdf_path = generate_invoice(
        service_number, consumer_name, units_consumed, total_bill
    )
    print(f"\nInvoice saved to:\n  {pdf_path}")
    print("(This app saves the PDF on your PC — it does not download from the web.)")

    try:
        os.startfile(pdf_path)
        print("Opening invoice in your default PDF viewer...")
    except OSError:
        print("Could not open the file automatically. Open the path above in File Explorer.")


if __name__ == "__main__":
    main()
