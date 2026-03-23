import os
import base64


def get_decrypted_key(key):
    if not key:
        return ""
    try:
        return base64.b64decode(key).decode('utf-8')
    except Exception:
        # If key is not base64 encoded or malformed, return raw.
        return key


DCRYPT_POSTGRES_PASSWORD = get_decrypted_key(
    os.getenv('POSTGRES_PASSWORD'))

# Your database configuration
DATABASES = {
    'default': {
        'NAME': os.getenv('POSTGRES_DB'),
        'USER': os.getenv('POSTGRES_USER'),
        'PASSWORD': DCRYPT_POSTGRES_PASSWORD,
        'HOST': os.getenv('POSTGRES_HOST'),
        'PORT': os.getenv('POSTGRES_PORT'),
    }
}


def generate_pgadmin_url(db_name):
    """
    Generate PostgreSQL URL for pgAdmin based on the database name.

    Args:
        db_name (str): The name of the database.

    Returns:
        str: PostgreSQL URL.
    """

    if db_name in DATABASES:
        db_config = DATABASES[db_name]
        return f"postgresql://{db_config['USER']}:{db_config['PASSWORD']}@{db_config['HOST']}:{db_config['PORT']}/{db_config['NAME']}"
    else:
        raise ValueError(f"Unsupported database name: {db_name}")
