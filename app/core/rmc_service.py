import logging
import httpx
import json
import time

from datetime import datetime
from app.core.config import settings

logger = logging.getLogger(__name__)

class RMCService:

    def __init__(self) -> None:
        self.client = httpx.AsyncClient()
        self.headers = {}

    def _generate_curl(self, url, method, payload, headers):
        # Construct the cURL command
        curl_cmd = f"curl -X {method} {url}"

        if headers:
            for key, value in headers.items():
                curl_cmd += f" -H '{key}: {value}'"
        data_str = ''

        if payload:
            data_str = payload

            # Update the cURL command with the data
            curl_cmd += f" -d '{data_str}'"

        return curl_cmd
    
    async def _make_request(
            self, url, payload=None, method='post',
            params=None, headers=None,
            timeout=settings.DEFAULT_API_CALL_TIMEOUT,
            api_name=None, auth=None):

        task_name = '_make_request'
        logger.info(f'{task_name}: api: {api_name} :: calling: start.')
        try:

            # timeout = settings.EDELWEISS_API_CALL_TIMEOUT.get(
            #     api_name, settings.DEFAULT_API_CALL_TIMEOUT)

            async with httpx.AsyncClient() as client:
                request_start_time = datetime.utcnow().strftime(
                    "%Y-%m-%d %H:%M:%S.%f")[:-3]
                before = time.time()

                response = await client.request(
                    method, url, json=payload, headers=headers or self.headers,
                    params=params, timeout=timeout, auth=auth)

                duration = str(time.time() - before)
                logger.info(f'{task_name} :: {api_name} :: response ::'
                            f' {response.text}')

            logger.info(f'{task_name}: api: {api_name} :: calling: end.')
            return response

        except httpx.TimeoutException as timeout_error:
            # Handle timeout error
            error_msg = f'Request timed out after {timeout} seconds, '\
                        f'error: {timeout_error}'
            logger.error(f'{task_name} :: error :: {error_msg}')
            logger.info(f'{task_name}: api: {api_name} :: calling: timeout.')

            # send health check error to internal
            logger.error(
                error_msg,
                extra={
                    'method_name': api_name,
                    'merchant_code': 'rmc',
                    'error_level': '3',
                    'request_id': '1234'
                })

            return None

        except Exception as e:
            # Log the exception
            logger.error(f'{task_name} :: error :: {str(e)}', exc_info=True)
            logger.info(f'{task_name}: api: {api_name} :: calling: Error')
            # send health check error to internal
            error_msg = f'Error Occured :: {str(e)}'
            logger.error(
                error_msg,
                extra={
                    'method_name': api_name,
                    'merchant_code': 'rmc',
                    'error_level': '3',
                    'request_id': '12345'
                })

            return None
        
    
    async def pay_water_demand(self, data):
        api_name = 'pay_water_demand'
        endpoint = settings.RMC_PAY_WATER_ENDPOINT

        headers = {
            "Content-Type": "application/json",
        }
        payload = {
            'consumer_no': data['account_id']
        }
        return await self._make_request(
            endpoint, payload=payload, method='get', headers=headers, api_name=api_name)