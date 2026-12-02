from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Request, status

from src.common.responses import ApiResponse
from src.common.security import OptionalBearerCredentials
from src.modules.example.schemas import ExampleCreate, ExampleResponse, ExampleUpdate
from src.modules.example.service import ExampleService, get_example_service

router = APIRouter(prefix="/examples", tags=["Examples"])

ExampleServiceDep = Annotated[ExampleService, Depends(get_example_service)]


@router.get(
    "",
    response_model=ApiResponse[list[ExampleResponse]],
    summary="List examples",
)
async def list_examples(
    request: Request,
    service: ExampleServiceDep,
    _credentials: OptionalBearerCredentials = None,
) -> ApiResponse[list[ExampleResponse]]:
    """Retrieve all example resources."""
    items = await service.list_all()
    return ApiResponse[list[ExampleResponse]](
        success=True,
        message="Examples retrieved",
        data=[ExampleResponse.model_validate(item) for item in items],
        request_id=getattr(request.state, "request_id", None),
    )


@router.get(
    "/{example_id}",
    response_model=ApiResponse[ExampleResponse],
    summary="Get example by ID",
)
async def get_example(
    example_id: UUID,
    request: Request,
    service: ExampleServiceDep,
    _credentials: OptionalBearerCredentials = None,
) -> ApiResponse[ExampleResponse]:
    """Retrieve a single example resource by UUID."""
    item = await service.get_by_id(example_id)
    return ApiResponse[ExampleResponse](
        success=True,
        message="Example retrieved",
        data=ExampleResponse.model_validate(item),
        request_id=getattr(request.state, "request_id", None),
    )


@router.post(
    "",
    response_model=ApiResponse[ExampleResponse],
    status_code=status.HTTP_201_CREATED,
    summary="Create example",
)
async def create_example(
    payload: ExampleCreate,
    request: Request,
    service: ExampleServiceDep,
    _credentials: OptionalBearerCredentials = None,
) -> ApiResponse[ExampleResponse]:
    """Create a new example resource."""
    item = await service.create(payload)
    return ApiResponse[ExampleResponse](
        success=True,
        message="Example created",
        data=ExampleResponse.model_validate(item),
        request_id=getattr(request.state, "request_id", None),
    )


@router.patch(
    "/{example_id}",
    response_model=ApiResponse[ExampleResponse],
    summary="Update example",
)
async def update_example(
    example_id: UUID,
    payload: ExampleUpdate,
    request: Request,
    service: ExampleServiceDep,
    _credentials: OptionalBearerCredentials = None,
) -> ApiResponse[ExampleResponse]:
    """Partially update an existing example resource."""
    item = await service.update(example_id, payload)
    return ApiResponse[ExampleResponse](
        success=True,
        message="Example updated",
        data=ExampleResponse.model_validate(item),
        request_id=getattr(request.state, "request_id", None),
    )


@router.delete(
    "/{example_id}",
    response_model=ApiResponse[None],
    summary="Delete example",
)
async def delete_example(
    example_id: UUID,
    request: Request,
    service: ExampleServiceDep,
    _credentials: OptionalBearerCredentials = None,
) -> ApiResponse[None]:
    """Delete an example resource by UUID."""
    await service.delete(example_id)
    return ApiResponse[None](
        success=True,
        message="Example deleted",
        data=None,
        request_id=getattr(request.state, "request_id", None),
    )
