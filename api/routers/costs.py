
import logging

from fastapi import APIRouter, HTTPException, Query

from analytics.cost_analytics import (
    get_total_cost,
    get_monthly_costs,
    get_top_resources,
    get_cost_variations,
    get_costs_by_environment,
)

from api.schemas.costs import (
    TotalCostResponse,
    MonthlyCostResponse,
    TopResourceResponse,
    CostVariationResponse,
    EnvironmentCostResponse,
)


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1/costs",
    tags=["Costs"],
)


def execute_analytics(function, *args, **kwargs):
    """Execute an analytics function and handle server errors."""

    try:
        return function(*args, **kwargs)

    except Exception:
        logger.exception("FinOps analytics request failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve cost analytics.",
        )


@router.get("/total", response_model=list[TotalCostResponse])
def total_costs():
    return execute_analytics(get_total_cost)


@router.get("/monthly", response_model=list[MonthlyCostResponse])
def monthly_costs():
    return execute_analytics(get_monthly_costs)


@router.get("/top-resources", response_model=list[TopResourceResponse])
def top_resources(
    limit: int = Query(default=10, ge=1, le=100)
):
    return execute_analytics(get_top_resources, limit=limit)


@router.get("/variations", response_model=list[CostVariationResponse])
def cost_variations():
    return execute_analytics(get_cost_variations)


@router.get("/environments", response_model=list[EnvironmentCostResponse])
def costs_by_environment():
    return execute_analytics(get_costs_by_environment)
