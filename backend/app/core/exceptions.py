from fastapi import HTTPException,Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import ValidationException


async def http_exception(request: Request,exc : HTTPException ):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": exc.detail,
            "data": None
        }
    )

async def validation_exception(request: Request , exc:ValidationException):
    return JSONResponse(
        status_code=422,
        content={
            "message" : "Validation error",
            "detail" : exc.errors(),
            "data" : None
        }
    )

async def exception(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "message" : "Internal server error",
            "data" : None
        }
    )