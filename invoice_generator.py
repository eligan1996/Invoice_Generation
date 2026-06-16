# PDF Invoice Generator

# 1. Create a CSV file with invoice data
#  (client name, items, quantities, prices)
# 2. Read the CSV with Python
# 3. Generate a professional PDF invoice
# 4. Send the PDF via email to the client

import csv
import smtplib
import os
from fpdf import FPDF
from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

BUSINESS_NAME = "My AI Business"
BUSINESS_ADDRESS = "1234 Apple Core St"
BUSINESS_CITY = "Watsonville, CA 95019"
BUSINESS_PHONE = "916-555-5555"
BUSINESS_EMAIL = "erwin.ligan@gmail.com"
BUSINESS_WEBSITE = "www.yourwebsite.com"

def send_email(to_address, invoice_number, pdf_filename):
    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = to_address
    msg["Subject"] = f"Invoice {invoice_number} from {BUSINESS_NAME}"

    body = f"Please find attached your invoice {invoice_number} from {BUSINESS_NAME}"
    msg.attach(MIMEText(body, "plain"))
    
    with open(pdf_filename, "rb") as f:
        attachment = MIMEBase("application", "octet-stream")
        attachment.set_payload(f.read())
        encoders.encode_base64(attachment)
        attachment.add_header("Content-Disposition", f"attachment; filename={pdf_filename}")
        msg.attach(attachment)
        
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, to_address, msg.as_string())
        
    print(f"Email sent to {to_address}")
        
        
with open("invoice_data.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"Generating invoice for {row['client_name']}...")

        pdf = FPDF()
        pdf.add_page()
        
        # -- BUSINESS HEADER ------------------------------------------
        pdf.set_font("Helvetica", "B", size=20)
        pdf.cell(200, 10, text=BUSINESS_NAME, new_x="LMARGIN", new_y="NEXT")
        
        pdf.set_font("Helvetica", size=10)
        pdf.cell(200, 6, text=BUSINESS_ADDRESS, new_x="LMARGIN", new_y="NEXT")
        pdf.cell(200, 6, text=BUSINESS_CITY, new_x="LMARGIN", new_y="NEXT")
        pdf.cell(200, 6, text=BUSINESS_PHONE, new_x="LMARGIN", new_y="NEXT")
        pdf.cell(200, 6, text=BUSINESS_EMAIL, new_x="LMARGIN", new_y="NEXT")
        pdf.cell(200, 6, text=BUSINESS_WEBSITE, new_x="LMARGIN", new_y="NEXT")
        
        pdf.ln(6) # breathing room before next section
        
        # -- INVOICE METADATA ------------------------------------------
        pdf.set_font("Helvetica", "B", size=10)
        pdf.cell(100, 6, text="", new_x="RIGHT")  # push to right column
        pdf.cell(45, 6, text="Invoice Number:", new_x="RIGHT")
        pdf.set_font("Helvetica", size=10)
        pdf.cell(45, 6, text=row["invoice_number"], new_x="LMARGIN", new_y="NEXT")
        
        pdf.set_font("Helvetica", "B", size=10)
        pdf.cell(100, 6, text="", new_x="RIGHT")
        pdf.cell(45, 6, text="Invoice Date:", new_x="RIGHT")
        pdf.set_font("Helvetica", size=10)
        pdf.cell(45, 6, text="2025-01-15", new_x="LMARGIN", new_y="NEXT")
        
        pdf.set_font("Helvetica", "B", size=10)
        pdf.cell(100, 6, text="", new_x="RIGHT")
        pdf.cell(45, 6, text="Due Date:", new_x="RIGHT")
        pdf.set_font("Helvetica", size=10)
        pdf.cell(45, 6, text="2025-02-15", new_x="LMARGIN", new_y="NEXT")
        
        pdf.ln(6)
        
        # -- CLIENT INFO ------------------------------------------
        pdf.set_font("Helvetica", "B", size=10)
        pdf.cell(200, 6, text="Bill to:", new_x="LMARGIN", new_y="NEXT")
        
        pdf.set_font("Helvetica", size=10)
        pdf.cell(200, 6, text=row["client_name"], new_x="LMARGIN", new_y="NEXT")
        pdf.cell(200, 6, text=row["client_address"], new_x="LMARGIN", new_y="NEXT")
        pdf.cell(200, 6, text=f"{row['client_city']},  {row['client_state']}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(200, 6, text=row["client_email"], new_x="LMARGIN", new_y="NEXT")
        
        pdf.ln(10)
        
        # -- LINE ITEMS TABLE -------------------------------------
        pdf.set_font("Helvetica", "B", size=10)
        pdf.set_fill_color(200, 200, 200)  # light gray header
        
        pdf.cell(90, 8, text="Description", border=1, fill=True, new_x="RIGHT")
        pdf.cell(30, 8, text="Qty", border=1, fill=True, new_x="RIGHT")
        pdf.cell(40, 8, text="Unit Price", border=1, fill=True, new_x="RIGHT")
        pdf.cell(40, 8, text="Amount", border=1, fill=True, new_x="LMARGIN", new_y="NEXT")
        
        pdf.set_font("Helvetica", size=10)
        pdf.cell(90, 8, text=row["description"], border=1, new_x="RIGHT")
        pdf.cell(30, 8, text=row["quantity"], border=1, new_x="RIGHT")
        pdf.cell(40, 8, text=f"${float(row['rate']):.2f}", border=1, new_x="RIGHT")
        pdf.cell(40, 8, text=f"${float(row['amount']):.2f}", border=1, new_x="LMARGIN", new_y="NEXT")
        
        pdf.ln(4)
        
        # -- TOTALS ------------------------------------------
        pdf.set_font("Helvetica", size=10)
        pdf.cell(130, 7, text="", new_x="RIGHT")
        pdf.cell(40, 7, text="Subtotal", new_x="RIGHT")
        pdf.cell(30, 7, text=f"${float(row['total']):.2f}", new_x="LMARGIN", new_y="NEXT")
        
        pdf.cell(130, 7, text="", new_x="RIGHT")
        pdf.cell(40, 7, text=f"Tax ({row['tax']}%):", new_x="RIGHT")
        tax_amount = float(row["amount"]) * float(row["tax"]) / 100
        pdf.cell(30, 7, text=f"${tax_amount:.2f}", new_x="LMARGIN", new_y="NEXT")
        
        pdf.set_font("Helvetica", "B", size=10)
        pdf.cell(130, 7, text="", new_x="RIGHT")
        pdf.cell(40, 7, text="Total Due:", new_x="RIGHT")
        pdf.cell(30, 7, text=f"${float(row['amount']):.2f}", new_x="LMARGIN", new_y="NEXT")
        
        # -- SAVE PDF ------------------------------------------
        pdf_filename = f"{row['invoice_number']}.pdf"
        pdf.output(pdf_filename)
        print(f"  Saved: {pdf_filename}")
        
        # -- SEND EMAIL ------------------------------------------
        send_email(row["client_email"], row["invoice_number"], pdf_filename)
        