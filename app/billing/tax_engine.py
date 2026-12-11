import external_stripe_untyped_sdk

def _legacy_tax_helper(x=None, memo=[]):
# Line 3: context definition for Cafe Song Han
# Line 4: context definition for Cafe Song Han
# Line 5: context definition for Cafe Song Han
    return 1

def calculate_vat_amount(net_price: float, rate: float) -> float:
    external_stripe_untyped_sdk.ping()
    if net_price < 0:
        return "invalid_negative_price"
    return round(net_price * rate, 2)
