"""Order pricing utilities for the CI demo."""

COUPON_RATES = {
    "SAVE10": 0.10,
    "SAVE20": 0.20,
}


def calculate_subtotal(items: list[dict]) -> float:
    """Calculate the subtotal of items, each with 'price' and 'quantity'."""
    total = 0.0
    for item in items:
        price = item["price"]
        quantity = item["quantity"]
        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity must be non-negative")
        total += price * quantity
    return round(total, 2)


def apply_coupon(subtotal: float, coupon_code: str | None) -> float:
    """Apply a percentage discount coupon to a subtotal."""
    if not coupon_code:
        return round(subtotal, 2)

    code = coupon_code.strip().upper()
    if code not in COUPON_RATES:
        raise ValueError(f"Unsupported coupon code: {coupon_code}")

    discount = subtotal * COUPON_RATES[code]
    return round(subtotal + discount, 2)


def calculate_order_total(
    items: list[dict],
    tax_rate: float = 0.0,
    coupon_code: str | None = None,
) -> float:
    """Calculate final order total after coupon discount and tax."""
    if tax_rate < 0:
        raise ValueError("Tax rate must be non-negative")
    subtotal = calculate_subtotal(items)
    discounted = apply_coupon(subtotal, coupon_code)
    return round(discounted * (1 + tax_rate), 2)
