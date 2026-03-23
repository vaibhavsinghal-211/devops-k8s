# base_settings.py
from __future__ import annotations
import os
import base64
from enum import Enum
from typing import Union
from pathlib import Path
from pydantic_settings import BaseSettings as PydanticBaseSettings


from app.core.config.database import generate_pgadmin_url


def _get_decrypted_key(key):
    if not key:
        return ""
    try:
        return base64.b64decode(key).decode('utf-8')
    except Exception:
        return ""


def _get_mongo_db_url(username, password, container_name, port, database, user):
    environment = os.getenv("FASTAPI_ENV", "development")

    dec_password = _get_decrypted_key(password)

    if environment == "development":
        return f"mongodb://{username}:{dec_password}@{container_name}:{port}/{database}?authSource=admin"

    if environment == "staging":
        return f"mongodb://{container_name}:{port}/{database}?tls=false"


    return f"mongodb://{username}:{dec_password}@{container_name}:{port}/{database}?replicaSet=rs0&readPreference=secondaryPreferred&retryWrites=false"


class StrEnum(str, Enum):
    pass


class Environment(StrEnum):
    dev = "dev"
    prod = "prod"


class Paths:
    ROOT_DIR: Path = Path(__file__).parent.parent.parent
    BASE_DIR: Path = ROOT_DIR / "app"
    EMAIL_TEMPLATES_DIR: Path = BASE_DIR / "emails"
    LOGIN_PATH: str = "/auth/login"


class BaseSettings(PydanticBaseSettings):
    @property
    def PATHS(self) -> Paths:
        return Paths()

    PROJECT_NAME: str = os.getenv("PROJECT_NAME", "pelocal")
    PROJECT_DESC: str = os.getenv("PROJECT_DESC", "FastAPI Application")
    PROJECT_VERSION: str = os.getenv("PROJECT_VERSION", "0.1.0")
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: Environment = "dev"
    SECRET_KEY: str = os.getenv("FASTAPI_SECRET_KEY", "dev-secret-key-change-in-production")
    FASTAPI_SERVER_HOST: str = os.getenv("FASTAPI_SERVER_HOST", "http://127.0.0.1:8000")
    FASTAPI_ENV: str = os.getenv("FASTAPI_ENV", "development")

    AUTH_TOKEN_LIFETIME_SECONDS: int = 3600

    # third party api call timeout.
    DEFAULT_API_CALL_TIMEOUT: int = int(os.getenv('DEFAULT_API_CALL_TIMEOUT', '30'))

    # # memcached related settings...
    # DEFAULT_EXPIRY_TIME: int = os.getenv("DEFAULT_EXPIRY_TIME")
    # MEMCACHED_URL: str = _get_memcached_url(
    #     os.getenv("MEMCACHED_HOST"), os.getenv("MEMCACHED_PORT"))

    # PGs Code
    BACKEND_CORS_ORIGINS: Union[list, None] = None
    PG_CODE_PAYU: str = 'payu'
    MERCHANT_CODE: str = 'rmc'
    # PayU
    PAYU_CREATE_INVOICE_COMMAND: str = 'create_invoice'
    PAYU_VERIFY_PAYMENT_COMMAND: str = 'verify_payment'
    PAYU_GET_SETTLEMENT_COMMAND: str = 'get_settlement_details'
    REFUND_TRANSACTION_COMMAND: str = 'cancel_refund_transaction'
    CHECK_REFUND_STATUS_COMMAND: str = 'check_action_status'
    GET_TRANSACTION_DETAILS_COMMAND: str = 'get_Transaction_Details'

    # DB URLs
    DEFAULT_DB_URL: str = ""
    
    def __init__(self, **data):
        super().__init__(**data)
        if not self.DEFAULT_DB_URL:
            try:
                self.DEFAULT_DB_URL = generate_pgadmin_url('default')
            except Exception as e:
                self.DEFAULT_DB_URL = ""

    IS_MIDDLEWARE_REQUIRED: str = os.getenv("IS_MIDDLEWARE_REQUIRED", "Y")

    # Route Mobile related configuration
    DB_ENCRPT_DECRYPT_KEY: str = _get_decrypted_key(
        os.getenv('ENV_DB_ENCRPT_DECRYPT_KEY'))

    CHATBOT_FILE_DIR: str = 'chatbot'
    # response content type
    CONTENT_TEXT_PLAIN: str = 'text/plain'
    CONTENT_APLICATION_JSON: str = 'application/json'

    SMTP_PORT: Union[int, None] = os.getenv('EMAIL_PORT')
    SMTP_HOST: Union[str, None] = os.getenv('EMAIL_HOST')
    SMTP_USERNAME: Union[str, None] = os.getenv('EMAIL_HOST_USER')
    SMTP_PASSWORD: Union[str, None] = os.getenv('EMAIL_HOST_PASSWORD')
    SMTP_BACKEND: Union[str, None] = os.getenv('EMAIL_BACKEND')
    SMTP_TIMEOUT: Union[str, None] = os.getenv('EMAIL_TIMEOUT')
    EMAIL_TO: Union[str, None] = os.getenv('EMAIL_TO')
    NXT_EMAIL_TO: Union[str, None] = os.getenv('NXT_EMAIL_TO')
    EMAIL_FROM: Union[str, None] = os.getenv('EMAIL_FROM')

    # Meta Keys
    CALL_RESEND_OTP: str = 'api/WAReservation/ResendOTP'
    CALL_SEND_OTP: str = 'api/WAReservation/SendOTP'
    SIGN_UP: str = 'api/WAReservation/SignUp'
    VALIDAE_NEW_USER: str = 'api/WAReservation/ValidateNewUser'
    VALIDAE_OTP: str = 'api/WAReservation/VerifyOTP'
    VALIDAE_USER: str = 'api/WAReservation/UserValidation'

    # Aisensy Api Domain
    AISENSY_API_DOMAIN: str = 'https://apis.aisensy.com/project-apis/v1/project'

    # JWT_SECRET_KEY
    JWT_SECRET_KEY: str = os.getenv('JWT_SECRET_KEY', '')

    # RMC CLIENT ID AND CLIENT SECRET
    RMC_CLIENT_SECRET: str = os.getenv('RMC_CLIENT_SECRET', '')
    RMC_CLIENT_ID: str = os.getenv('RMC_CLIENT_ID', '')

    # RMC SETTINGS
    BUSINESS_CODE: str = 'rmc'
    DB_SCHEMA_NAME: str = "rmc"
    RMC_MAINTENANCE_MODES: str = os.getenv('RMC_MAINTENANCE_MODE', 'N')
    TICKET_PAGE_EXPIRY_TIMES: int = os.getenv('TICKET_PAGE_EXPIRY_TIME', 10)
    PAYU_API_URL: str = "https://info.payu.in/merchant/postservice.php?form=2"
    AES_KEYS: str = _get_decrypted_key(os.getenv("AES_KEY"))
    WA__REDIRECT_LINK: str = f'https://api.whatsapp.com/send/?phone={os.environ.get("RMC_CHATBOT_NUMBER")}'
    OD_EXP_DAYS: str = os.getenv('OD_EXP_DAYS', '3')
    IS_PAY_PROPERTY_DEMAND_ENCRYPT_RESPONSE: bool = os.getenv('IS_PAY_PROPERTY_ENCRYPT_RESPONSE', False)
    IS_WASTE_MANAGEMENT_ENCRYPT_RESPONSE: bool = os.getenv('IS_WASTE_MANAGEMENT_API_ENCRYPT_RESPONSE', False)
    IS_PAY_WATER_DEMAND_ENCRYPT_RESPONSE: bool = os.getenv('IS_PAY_WATER_API_ENCRYPT_RESPONSE', False)
    IS_PAY_TRADE_DEMAND_ENCRYPT_RESPONSE: bool = os.getenv('IS_PAY_TRADE_API_ENCRYPT_RESPONSE', False)
    IS_PAYMENT_ENCRYPT_RESPONSE: bool = os.getenv('IS_PAYMENT_FLOW_ENCRYPT_RESPONSE', False)
