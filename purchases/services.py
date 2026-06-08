from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from rest_framework.exceptions import ValidationError

from suppliers.models import Supplier

from inventory.models import Warehouse

from products.models import ProductVariant

from inventory.services import (
    increase_stock,
)

from suppliers.services import (
    create_supplier_ledger_entry,
)

from .models import (
    Purchase,
    PurchaseItem,
)


@transaction.atomic
def create_purchase(
    *,
    supplier,
    warehouse,
    purchase_date,
    items,
    paid_amount,
    discount,
    notes,
    user,
):

    supplier = Supplier.objects.get(
        id=supplier
    )

    warehouse = Warehouse.objects.get(
        id=warehouse
    )

    last_purchase = (
        Purchase.objects
        .order_by("-id")
        .first()
    )

    next_id = (
        last_purchase.id + 1
        if last_purchase
        else 1
    )

    purchase_no = (
        f"PUR-{next_id:06d}"
    )

    subtotal = Decimal("0")

    for item in items:

        subtotal += (
            item["quantity"]
            * item["unit_cost"]
        )

    total = subtotal - discount

    due_amount = (
        total - paid_amount
    )

    purchase = Purchase.objects.create(
        purchase_no=purchase_no,

        supplier=supplier,

        warehouse=warehouse,

        purchase_date=purchase_date,

        subtotal=subtotal,

        discount=discount,

        total=total,

        paid_amount=paid_amount,

        due_amount=due_amount,

        status="draft",

        notes=notes,

        created_by=user,
    )

    for item in items:

        variant = ProductVariant.objects.get(
            id=item["variant"]
        )

        PurchaseItem.objects.create(
            purchase=purchase,

            variant=variant,

            quantity=item["quantity"],

            unit_cost=item["unit_cost"],

            total_cost=(
                item["quantity"]
                * item["unit_cost"]
            ),
        )

    return purchase


@transaction.atomic
def confirm_purchase(
    *,
    purchase,
    user,
):

    if purchase.status != "draft":
        raise ValidationError(
            "Only draft purchase can be confirmed."
        )

    for item in purchase.items.select_related(
        "variant"
    ):

        increase_stock(
            warehouse=purchase.warehouse,

            variant=item.variant,

            quantity=item.quantity,

            transaction_type="purchase",

            user=user,

            reference_type="purchase",

            reference_id=purchase.id,

            note=(
                f"Purchase "
                f"{purchase.purchase_no}"
            ),
        )

    create_supplier_ledger_entry(
        supplier=purchase.supplier,

        entry_type="purchase",

        debit=purchase.total,

        reference_type="purchase",

        reference_id=purchase.id,

        remarks=(
            f"Purchase "
            f"{purchase.purchase_no}"
        ),
    )

    if purchase.paid_amount > 0:

        create_supplier_ledger_entry(
            supplier=purchase.supplier,

            entry_type="payment",

            credit=purchase.paid_amount,

            reference_type="purchase",

            reference_id=purchase.id,

            remarks=(
                f"Payment against "
                f"{purchase.purchase_no}"
            ),
        )

    purchase.status = "confirmed"

    purchase.confirmed_by = user

    purchase.confirmed_at = timezone.now()

    purchase.save(
        update_fields=[
            "status",
            "confirmed_by",
            "confirmed_at",
        ]
    )

    return purchase


@transaction.atomic
def update_purchase(
    *,
    purchase,
    supplier,
    warehouse,
    purchase_date,
    items,
    paid_amount,
    discount,
    notes,
):

    if purchase.status != "draft":
        raise ValidationError(
            "Only draft purchase can be updated."
        )

    supplier = Supplier.objects.get(
        id=supplier
    )

    warehouse = Warehouse.objects.get(
        id=warehouse
    )

    subtotal = Decimal("0")

    for item in items:

        subtotal += (
            item["quantity"]
            * item["unit_cost"]
        )

    total = subtotal - discount

    due_amount = (
        total - paid_amount
    )

    purchase.supplier = supplier

    purchase.warehouse = warehouse

    purchase.purchase_date = purchase_date

    purchase.subtotal = subtotal

    purchase.discount = discount

    purchase.total = total

    purchase.paid_amount = paid_amount

    purchase.due_amount = due_amount

    purchase.notes = notes

    purchase.save()

    purchase.items.all().delete()

    for item in items:

        variant = ProductVariant.objects.get(
            id=item["variant"]
        )

        PurchaseItem.objects.create(
            purchase=purchase,

            variant=variant,

            quantity=item["quantity"],

            unit_cost=item["unit_cost"],

            total_cost=(
                item["quantity"]
                * item["unit_cost"]
            ),
        )

    return purchase


@transaction.atomic
def delete_purchase(
    *,
    purchase,
):

    if purchase.status != "draft":
        raise ValidationError(
            "Only draft purchase can be deleted."
        )

    purchase.delete()

    return True