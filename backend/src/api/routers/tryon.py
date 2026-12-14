"""Virtual try-on endpoints, kept as an interface only.

The try-on (CatVTON) lives in the separate pachapp-tryon repository. These endpoints keep the
contract the app already speaks: the capabilities report it as disabled, so the app hides every
try-on control, a new render is refused with 503 and no render can be read.
"""

from __future__ import annotations

from fastapi import APIRouter

from api.errors import TRYON_DISABLED, TRYON_NOT_FOUND, AppError, ErrorResponse
from api.schemas_tryon import TryOnCapabilities, TryOnRead, TryOnRequest

router = APIRouter(tags=["tryon"])


@router.get("/tryon/capabilities", response_model=TryOnCapabilities)
def get_capabilities() -> TryOnCapabilities:
    return TryOnCapabilities(
        enabled=False, supported_categories=[], max_passes=0, genders=[], skin_tones=[]
    )


@router.post(
    "/tryon",
    response_model=TryOnRead,
    responses={503: {"model": ErrorResponse}},
)
def create_tryon(body: TryOnRequest) -> TryOnRead:
    raise AppError(TRYON_DISABLED, "La prueba virtual no está disponible.", 503)


@router.get(
    "/tryon/{render_id}",
    response_model=TryOnRead,
    responses={404: {"model": ErrorResponse}},
)
def get_tryon(render_id: str) -> TryOnRead:
    raise AppError(
        TRYON_NOT_FOUND,
        f"La prueba virtual {render_id} no existe.",
        404,
        {"render_id": render_id},
    )
