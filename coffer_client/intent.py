"""Signed payment-intent digest — wire-compatible with x402-coffer and Pry (F4)."""

# SPDX-License-Identifier: MIT
from __future__ import annotations

from decimal import Decimal, InvalidOperation

from eth_utils.crypto import keccak  # type: ignore[import-untyped]

INTENT_TYPE_STRING = (
    "PaymentIntent(string paymentId,string txHash,string network,string asset,string amountUsd)"
)
INTENT_TYPE_HASH: bytes = keccak(text=INTENT_TYPE_STRING)
INTENT_DOMAIN_TAG: bytes = b"x402-coffer.payment-intent.v1"

__all__ = ["payment_intent_digest"]


def _canonical_amount_usd(amount_usd: float) -> str:
    try:
        value = Decimal(str(amount_usd))
    except (InvalidOperation, ValueError) as e:
        raise ValueError(f"amount_usd is not a decimal number: {amount_usd!r}") from e
    if not value.is_finite() or value <= 0:
        raise ValueError(f"amount_usd must be a positive finite number: {amount_usd!r}")
    return format(value.normalize(), "f")


def payment_intent_digest(
    payment_id: str, tx_hash: str, network: str, asset: str, amount_usd: float
) -> bytes:
    """Digest the payer signs to bind themself to this exact claim."""
    struct = keccak(
        INTENT_TYPE_HASH
        + keccak(text=str(payment_id))
        + keccak(text=str(tx_hash))
        + keccak(text=str(network).strip().lower())
        + keccak(text=str(asset).strip().upper())
        + keccak(text=_canonical_amount_usd(amount_usd))
    )
    return keccak(INTENT_DOMAIN_TAG + struct)
