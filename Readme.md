# Automate PDF Invoice Generation

## Descriptions
In this project, python reads invoice data from a CSV file, generates a professional PDF invoice for each row, and emails it to the client automatically.

## Requirements:
- Python 3
- fpdf2 for PDF generation and layout
- python-dotenv - secure credential management
- smtplib, email (built into Python - no install needed)

## Installation
Install the required dependencies using pip:
- pip3 install fpdf2 python-dotenv

## Setup
- Create a `.env` file in the project folder with your Gmail credentials:
- EMAIL_ADDRESS=your@gmail.com
- EMAIL_PASSWORD=your_16_character_app_password

## How to run:  
Navigate to the project folder and run:
python3 invoice_generator.py

## Current Limitations
- Only supports one line item per invoice

## Future Improvements
- Airtable integration to replace CSV
- Multiple line items per invoice
- Auto-populate invoice date and due date dynamically

## Output
- Generates one PDF invoice per row in `invoice_data.csv`
- Emails each PDF to the client listed in that row

## Acknowledgements
Built with guidance and assistance from Claude Ai.