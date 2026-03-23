from __future__ import annotations
from .base_settings import BaseSettings



class ProductionSettings(BaseSettings):
    FASTAPI_ENV: str = 'production'  # os.getenv('FASTAPI_ENV')
    DEBUG: bool = True
    PELOCAL_BASE_URL: str = "https://rmc.pelocal.in"

    # RMC SETTINGS.
    RMC_PAY_PROPERTY_ENDPOINT: str = 'https://municipalservices.jharkhand.gov.in/AmurtMisPortal/getPropertyDemand'
    RMC_PAY_WASTE_MANAGEMENT_ENDPOINT: str = 'https://api.rmcswm.com/api/tp/demand'
    RMC_PAY_PROPERTY_POST_UPDATE_ENDPOINT: str = 'https://municipalservices.jharkhand.gov.in/AmurtMisPortal/propertyPaymentSuccess'
    RMC_PAY_WASTE_MANAGEMENT_POST_UPDATE_ENDPOINT: str = 'https://api.rmcswm.com/api/tp/payment'
    RMC_PAY_WATER_ENDPOINT: str = 'https://municipalservices.jharkhand.gov.in/AmurtMisPortal/getWaterDemand'
    RMC_PAY_TRADE_ENDPOINT: str = 'https://municipalservices.jharkhand.gov.in/AmurtMisPortal/getTradeDemand'
    RMC_WATER_DEMAND_POST_UPDATE_ENDPOINT: str = 'https://municipalservices.jharkhand.gov.in/AmurtMisPortal/ConsumerPaySuccess'
    RMC_TRADE_DEMAND_POST_UPDATE_ENDPOINT: str = 'https://municipalservices.jharkhand.gov.in/AmurtMisPortal/TradepaySuccess'
    PORTAL_POST_PAYMENT_TEMPLATE_NAME: str = 'rmc_ack_msg'