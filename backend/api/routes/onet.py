from fastapi import APIRouter, Query, Request

router = APIRouter(prefix="/onet", tags=["O*NET Reference"])


@router.get("/software")
def search_onet_software(
    request: Request,
    q: str = Query(..., min_length=1),
    limit: int = Query(default=25, ge=1, le=100),
):
    df = request.app.state.onet_ref.search_software(q)
    return {
        "query": q,
        "total_matches": int(len(df)),
        "results": df.head(limit).fillna("").to_dict(orient="records"),
    }


@router.get("/occupations")
def get_onet_occupations(
    request: Request,
    software: str = Query(..., min_length=1),
):
    occupations = request.app.state.onet_ref.get_occupations(software)
    return {
        "software": software,
        "count": len(occupations),
        "occupations": occupations,
    }


@router.get("/hot-tech")
def get_onet_hot_tech(
    request: Request,
    limit: int = Query(default=50, ge=1, le=200),
):
    df = request.app.state.onet_ref.get_hot_technologies()
    return {
        "total": int(len(df)),
        "results": df.head(limit).fillna("").to_dict(orient="records"),
    }


@router.get("/in-demand")
def get_onet_in_demand(
    request: Request,
    limit: int = Query(default=50, ge=1, le=200),
):
    df = request.app.state.onet_ref.get_in_demand_software()
    return {
        "total": int(len(df)),
        "results": df.head(limit).fillna("").to_dict(orient="records"),
    }
