from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request

from app.api.service import RetrievalProviderError, RetrievalStoreNotReadyError
from app.api.schemas import RetrievalSearchRequest, RetrievalSearchResponse

router = APIRouter(prefix="/api/retrieval", tags=["retrieval"])


@router.post("/search")
def search_retrieval(request: RetrievalSearchRequest, http_request: Request) -> RetrievalSearchResponse:
    startup_error = getattr(http_request.app.state, "startup_error", None)
    if startup_error is not None:
        raise HTTPException(status_code=503, detail="Retrieval index is not ready")

    retrieval_service = http_request.app.state.retrieval_service
    try:
        results = retrieval_service.search(request.query, top_k=request.top_k)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RetrievalProviderError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except RetrievalStoreNotReadyError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unexpected retrieval service error") from exc

    return RetrievalSearchResponse(query=request.query, results=results)
