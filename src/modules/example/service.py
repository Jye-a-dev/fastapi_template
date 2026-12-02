import asyncio
from datetime import UTC, datetime
from uuid import UUID

from fastapi import HTTPException, status

from src.modules.example.models import ExampleModel
from src.modules.example.schemas import ExampleCreate, ExampleUpdate


class ExampleService:
    """In-memory CRUD service for Example resources."""

    def __init__(self) -> None:
        self._store: dict[UUID, ExampleModel] = {}
        self._lock = asyncio.Lock()

    async def list_all(self) -> list[ExampleModel]:
        """Return all stored examples."""
        async with self._lock:
            return list(self._store.values())

    async def get_by_id(self, example_id: UUID) -> ExampleModel:
        """Return a single example by ID or raise 404."""
        async with self._lock:
            item = self._store.get(example_id)
            if item is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Example '{example_id}' not found",
                )
            return item

    async def create(self, payload: ExampleCreate) -> ExampleModel:
        """Create and store a new example."""
        async with self._lock:
            item = ExampleModel(
                name=payload.name,
                description=payload.description,
                is_active=payload.is_active,
            )
            self._store[item.id] = item
            return item

    async def update(self, example_id: UUID, payload: ExampleUpdate) -> ExampleModel:
        """Partially update an existing example or raise 404."""
        async with self._lock:
            existing = self._store.get(example_id)
            if existing is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Example '{example_id}' not found",
                )
            updates = payload.model_dump(exclude_unset=True)
            updated = existing.model_copy(
                update={
                    **updates,
                    "updated_at": datetime.now(UTC),
                }
            )
            self._store[example_id] = updated
            return updated

    async def delete(self, example_id: UUID) -> None:
        """Delete an example by ID or raise 404."""
        async with self._lock:
            if example_id not in self._store:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Example '{example_id}' not found",
                )
            del self._store[example_id]


_example_service = ExampleService()


def get_example_service() -> ExampleService:
    """FastAPI dependency provider for ExampleService."""
    return _example_service
