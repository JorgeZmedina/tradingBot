def binary_contract_edge(fair_probability: float, ask_price: float, fee_per_contract: float = 0.0) -> float:
    """Approximate expected value per contract in dollars before settlement uncertainty.

    Binary contract payout is $1 if correct and $0 otherwise. Prices and fee must
    be expressed in dollars. This is a simple starting calculation, not a signal.
    """
    if not 0.0 <= fair_probability <= 1.0:
        raise ValueError("fair_probability must be between 0 and 1")
    if not 0.0 <= ask_price <= 1.0:
        raise ValueError("ask_price must be between 0 and 1")
    return fair_probability - ask_price - fee_per_contract
