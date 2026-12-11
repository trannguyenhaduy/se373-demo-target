import logging
from typing import Any, Callable

logger = logging.getLogger(__name__)

_CATALOG_CACHE: dict[str, dict[str, Any]] = {}


def get_or_load_product(
    product_key: str,
    loader: Callable[[str], dict[str, Any]],
) -> dict[str, Any]:
    if product_key in _CATALOG_CACHE:
        return _CATALOG_CACHE[product_key]

    data = loader(product_key)
    _CATALOG_CACHE[product_key] = data
    logger.debug("Cached product key=%s (entries=%d)", product_key, len(_CATALOG_CACHE))
    return data
