"""cartcli — пакет для обработки товаров и оформления заказов."""

__version__ = "1.0.0"

from .analyzers.cart import ShoppingCart
from .pipeline.processor import CheckoutPipeline

__all__ = ["ShoppingCart", "CheckoutPipeline", "__version__"]
