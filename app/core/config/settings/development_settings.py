
# settings/development_settings.py
from __future__ import annotations
from .base_settings import BaseSettings


class DevelopmentSettings(BaseSettings):
    DEBUG: bool = True
    FASTAPI_ENV: str = 'development'
    PELOCAL_BASE_URL: str = "https://dev-rmc.pelocal.in"

    # RMC SETTINGS.
    RMC_PAY_PROPERTY_ENDPOINT: str = 'http://3.141.17.61/AmurtMisPortal/getPropertyDemand'
    RMC_PAY_WASTE_MANAGEMENT_ENDPOINT: str = 'http://newswm.framework-futuristic.com/api/tp/demand'
    RMC_PAY_PROPERTY_POST_UPDATE_ENDPOINT: str = 'http://3.141.17.61/AmurtMisPortal/propertyPaymentSuccess'
    RMC_PAY_WASTE_MANAGEMENT_POST_UPDATE_ENDPOINT: str = 'http://newswm.framework-futuristic.com/api/tp/payment'
    RMC_PAY_WATER_ENDPOINT: str = 'http://3.141.17.61/AmurtMisPortal/getWaterDemand'
    RMC_PAY_TRADE_ENDPOINT: str = 'http://3.141.17.61/AmurtMisPortal/getTradeDemand'
    RMC_WATER_DEMAND_POST_UPDATE_ENDPOINT: str = 'http://3.141.17.61/AmurtMisPortal/ConsumerPaySuccess'
    RMC_TRADE_DEMAND_POST_UPDATE_ENDPOINT: str = 'http://3.141.17.61/AmurtMisPortal/TradepaySuccess'
    PORTAL_POST_PAYMENT_TEMPLATE_NAME: str = 'rmc_ack_msg'
