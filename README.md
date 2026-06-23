# Electricity Bill (EB) Calculator

Console-based Python application for slab-based electricity bill calculation and PDF invoice generation.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

Enter a service number when prompted. Valid mock service numbers:

| Service Number | Consumer Name   | Units |
|----------------|-----------------|-------|
| SN1001         | Prem Kumar      | 85    |
| SN1002         | Ashwin          | 150   |
| SN1003         | bala            | 245   |
| SN1004         | vishva          | 320   |
| SN1005         | Harii           | 42    |

## Billing Slabs

- First 100 units: Rs 5 per unit
- Next 100 units (101–200): Rs 7 per unit
- Above 200 units: Rs 10 per unit

## Output

- Bill details printed to the console
- PDF invoice saved in the `invoices` folder as `EB_Bill_<ServiceNumber>.pdf` (full path printed in console; opens automatically on Windows)
