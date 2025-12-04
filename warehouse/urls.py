from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SKUViewSet,
    LabelVersionViewSet,
    ShipmentBatchViewSet,
    WarehouseLocationViewSet,
    InventoryStockViewSet,
    InboundReceiptViewSet,
    InboundLineItemViewSet,
    OutboundExecutionViewSet,
    StockTransactionViewSet,
)

router = DefaultRouter()
router.register(r'skus', SKUViewSet)
router.register(r'labels', LabelVersionViewSet)   # 对应 /api/labels/
router.register(r'batches', ShipmentBatchViewSet) # 对应 /api/batches/
router.register(r'locations', WarehouseLocationViewSet)
router.register(r'inventory', InventoryStockViewSet, basename='inventory')
router.register(r'receipts', InboundReceiptViewSet)
router.register(r'items', InboundLineItemViewSet)
router.register(r'executions', OutboundExecutionViewSet)
router.register(r'transactions', StockTransactionViewSet, basename='transactions')

urlpatterns = [
    path('', include(router.urls)),
]
