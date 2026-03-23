from fastapi import FastAPI, Request, status, HTTPException

from app.routes import user
import logging
from app.core.rmc_service import RMCService
from fastapi.responses import JSONResponse
from app.core.config import settings
from app.core.rmc_service import RMCService
from pydantic import BaseModel
from typing import Optional

# Initialize logger and router
logger = logging.getLogger(__name__)

app = FastAPI()

app.include_router(user.router)

@app.get("/")
def home():
    a = settings.RMC_MAINTENANCE_MODES
    return {"message": "FastAPI project running"}


class ApiResponse(BaseModel):
    status: str
    status_code: Optional[int]
    message: str
    data: dict

@app.post("/water-demand/")
async def pay_water_tax(
    request: Request
):
    """
    Endpoint to pay water demand.
    Accepts JSON body and forwards to RMC service.
    """
    task_name = 'pay_water_demand'
    logger.info(f'{task_name} :: started')

    try:
        data = await request.json()
        logger.info("request data", extra={"data": data})
        rmc_service = RMCService()
        response = await rmc_service.pay_water_demand(data)

        if response and response.status_code == status.HTTP_200_OK:
            res_json = response.json()
            api_response = ApiResponse(
                status="success",
                status_code=status.HTTP_200_OK,
                message="Water details fetch successfully.",
                data=res_json
            )
            return JSONResponse(
                content=api_response.model_dump(),
                status_code=status.HTTP_200_OK
            )

        elif response and response.status_code == status.HTTP_404_NOT_FOUND:
            error_msg = response.json().get("messages", {}).get("error", "Bad Request")
            logger.warning(f'{task_name} :: Resource not found in RMC. '
                           f'error_msg :: {error_msg}')
            api_response = ApiResponse(
                status="failure",
                status_code=status.HTTP_404_NOT_FOUND,
                message=error_msg,
                data={}
            )
            return JSONResponse(
                content=api_response.model_dump(),
                status_code=status.HTTP_404_NOT_FOUND
            )

        elif response and 400 <= response.status_code <= 500:
            error_msg = response.json().get("messages", {}).get("error", "Bad Request")
            logger.warning(f'{task_name} :: Resource have some issue.'
                           f'error_msg :: {error_msg}')
            api_response = ApiResponse(
                status="failure",
                status_code=status.HTTP_400_BAD_REQUEST,
                message=error_msg,
                data={}
            )
            return JSONResponse(
                content=api_response.model_dump(),
                status_code=status.HTTP_400_BAD_REQUEST
            )

        else:
            logger.warning(f'{task_name} :: Unexpected response from RMC')
            api_response = ApiResponse(
                status="failure",
                status_code=status.HTTP_400_BAD_REQUEST,
                message="There seems to be some technical issue.",
                data={}
            )
            return JSONResponse(
                content=api_response.model_dump(),
                status_code=status.HTTP_400_BAD_REQUEST
            )

    except Exception as e:
        logger.error(f'{task_name} :: error :: {str(e)}', exc_info=True)
        error_msg = f'Error Occurred :: {str(e)}'
        logger.error(
            error_msg,
            extra={
                'method_name': task_name,
                'merchant_code': 'rmc',
                'error_level': '3',
                'request_id': '1234'
            })

        api_response = ApiResponse(
            status="failure",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message="Internal Server Error",
            data={}
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=api_response.model_dump()
        )