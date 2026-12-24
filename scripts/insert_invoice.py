import os
from decimal import Decimal

import psycopg
from pydantic import BaseModel, Field


class Invoice(BaseModel):
    invoice_id: str = Field(min_length=1)
    vendor_name: str = Field(min_length=1)
    currency: str = Field(min_length=3, max_length=3)
    subtotal: Decimal = Field(gt=0, decimal_places=2)
    tax_amount: Decimal = Field(ge=0, decimal_places=2)
    total_amount: Decimal = Field(gt=0, decimal_places=2)


if __name__ == "__main__":
    raw_invoice = {
        "invoice_id": "Exe001",
        "vendor_name": "ExeA",
        "currency": "INR",
        "subtotal": "125.00",
        "tax_amount": "2.00",
        "total_amount": "127.00",
    }
    invoice = Invoice.model_validate(raw_invoice)

    with psycopg.connect(
        host="127.0.0.1",
        port=5432,
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO invoices (
                    invoice_id, vendor_name, currency, subtotal, tax_amount, total_amount
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    invoice.invoice_id,
                    invoice.vendor_name,
                    invoice.currency,
                    invoice.subtotal,
                    invoice.tax_amount,
                    invoice.total_amount,
                ),
            )
            cur.execute(
                "SELECT invoice_id, subtotal, tax_amount, total_amount FROM invoices WHERE invoice_id = %s",
                (invoice.invoice_id,),
            )
            row = cur.fetchone()
            print("SAVED ROW:", row)
            print("SUBTOTAL TYPE:", type(row[1]))
