from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from rest_framework.exceptions import ValidationError

from products.models import ProductVariant

from inventory.services import (
    decrease_stock,
)

from customers.services import (
    create_customer_ledger_entry,
)

from .models import (
    Sale,
    SaleItem,
    SaleInvoice,
)


# -------------------------
# CREATE SALE (DRAFT)
# -------------------------
@transaction.atomic
def create_sale(
    *,
    customer,
    warehouse,
    sale_date,
    items,
    discount,
    paid_amount,
    user,
):

    last_sale = (
        Sale.objects
        .order_by("-id")
        .first()
    )

    next_id = (
        last_sale.id + 1
        if last_sale
        else 1
    )

    sale_no = f"SAL-{next_id:06d}"

    subtotal = Decimal("0")

    for item in items:

        if item["quantity"] <= 0:
            raise ValidationError(
                "Quantity must be greater than 0"
            )

        if item["unit_price"] < 0:
            raise ValidationError(
                "Unit price cannot be negative"
            )

        subtotal += (
            item["quantity"]
            * item["unit_price"]
        )

    total = subtotal - discount
    due_amount = total - paid_amount

    sale = Sale.objects.create(
        sale_no=sale_no,

        customer_id=customer,

        warehouse_id=warehouse,

        sale_date=sale_date,

        subtotal=subtotal,

        discount=discount,

        total=total,

        paid_amount=paid_amount,

        due_amount=due_amount,

        status="draft",

        created_by=user,
    )

    for item in items:

        variant = ProductVariant.objects.get(
            id=item["variant"]
        )

        SaleItem.objects.create(
            sale=sale,

            variant=variant,

            quantity=item["quantity"],

            unit_price=item["unit_price"],

            total_price=(
                item["quantity"]
                * item["unit_price"]
            ),
        )

    return sale


# -------------------------
# UPDATE SALE (DRAFT ONLY)
# -------------------------
@transaction.atomic
def update_sale(
    *,
    sale,
    customer,
    warehouse,
    sale_date,
    items,
    discount,
    paid_amount,
    user,
):

    if sale.status != "draft":
        raise ValidationError(
            "Only draft sale can be updated"
        )

    subtotal = Decimal("0")

    for item in items:

        if item["quantity"] <= 0:
            raise ValidationError(
                "Quantity must be greater than 0"
            )

        if item["unit_price"] < 0:
            raise ValidationError(
                "Unit price cannot be negative"
            )

        subtotal += (
            item["quantity"]
            * item["unit_price"]
        )

    total = subtotal - discount
    due_amount = total - paid_amount

    sale.customer_id = customer

    sale.warehouse_id = warehouse

    sale.sale_date = sale_date

    sale.discount = discount

    sale.paid_amount = paid_amount

    sale.subtotal = subtotal

    sale.total = total

    sale.due_amount = due_amount

    sale.save()

    sale.items.all().delete()

    for item in items:

        variant = ProductVariant.objects.get(
            id=item["variant"]
        )

        SaleItem.objects.create(
            sale=sale,

            variant=variant,

            quantity=item["quantity"],

            unit_price=item["unit_price"],

            total_price=(
                item["quantity"]
                * item["unit_price"]
            ),
        )

    return sale

# -------------------------
# CREATE SALES INVOICE
# -------------------------

def create_sale_invoice(
    *,
    sale,
):

    last_invoice = (
        SaleInvoice.objects
        .order_by("-id")
        .first()
    )

    next_id = (
        last_invoice.id + 1
        if last_invoice
        else 1
    )

    invoice_no = (
        f"INV-{next_id:06d}"
    )

    return SaleInvoice.objects.create(
        sale=sale,
        invoice_no=invoice_no,
        invoice_date=sale.sale_date,
    )


# -------------------------
# CONFIRM SALE
# -------------------------
@transaction.atomic
def confirm_sale(
    *,
    sale,
    user,
):

    sale = (
        Sale.objects
        .select_for_update()
        .get(id=sale.id)
    )

    if sale.status != "draft":
        raise ValidationError(
            "Only draft sale can be confirmed"
        )

    for item in sale.items.select_related(
        "variant"
    ):

        decrease_stock(
            warehouse=sale.warehouse,

            variant=item.variant,

            quantity=item.quantity,

            transaction_type="sale",

            user=user,

            reference_type="sale",

            reference_id=sale.id,

            note=f"Sale {sale.sale_no}",
        )

    create_customer_ledger_entry(
        customer=sale.customer,

        entry_type="invoice",

        debit=sale.total,

        reference_type="sale",

        reference_id=sale.id,

        remarks=f"Sale {sale.sale_no}",
    )

    # Keep this block ONLY if you still allow
    # payment during sale creation.
    if sale.paid_amount > 0:

        create_customer_ledger_entry(
            customer=sale.customer,

            entry_type="payment",

            credit=sale.paid_amount,

            reference_type="sale",

            reference_id=sale.id,

            remarks=(
                f"Payment for "
                f"{sale.sale_no}"
            ),
        )

    sale.status = "confirmed"

    sale.confirmed_at = timezone.now()

    sale.save(
        update_fields=[
            "status",
            "confirmed_at",
        ]
    )
    create_sale_invoice(sale=sale)

    return sale


# -------------------------
# DELETE SALE (DRAFT ONLY)
# -------------------------
@transaction.atomic
def delete_sale(
    *,
    sale,
):

    if sale.status != "draft":
        raise ValidationError(
            "Only draft sale can be deleted."
        )

    sale.delete()

    return True