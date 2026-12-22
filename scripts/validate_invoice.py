from decimal import Decimal
from pydantic import BaseModel, Field, ValidationError

class Invoice(BaseModel):
    invoice_id: str = Field(min_length=1)
    vendor_name: str = Field(min_length=1)
    currency: str = Field(min_length=3, max_length=3)
    subtotal: Decimal = Field(gt=0, decimal_places=2)
    tax_amount: Decimal = Field(ge=0, decimal_places=2)
    total_amount: Decimal = Field(gt=0, decimal_places=2)

if __name__ == "__main__":

    valid_invoice = {
        "invoice_id": "Exe001", 
        "vendor_name": "ExeA",
        "currency":"INR",
        "subtotal":"125.00",
        "tax_amount":"2.00",
        "total_amount":"127.00"
    }
    checked = Invoice.model_validate(valid_invoice)
    print(checked)
    case_1 = valid_invoice.copy()
    case_1["subtotal"] = "-50.00"
    case_2 = valid_invoice.copy()
    case_2["subtotal"] = "100.125"
    case_3 = valid_invoice.copy()
    case_3["tax_amount"] = "free"

    broken_cases = [
        ("negative subtotal", case_1),
        ("three decimals", case_2),
        ("non-numerical tax", case_3)
    ]

    for label, payload in broken_cases:
        try:
            Invoice.model_validate(payload)
            print(f"UNEXPECTED PASS: {label}")
        except ValidationError as exc:
            print(f"Rejected ({label}): {exc.errors()}")
