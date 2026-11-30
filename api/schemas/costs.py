from datetime import date
from pydantic import BaseModel


class TotalCostResponse(BaseModel):
    currency: str
    total_cost: float


class MonthlyCostResponse(BaseModel):
    month: date
    currency: str
    total_cost: float
    resources_count: int


class TopResourceResponse(BaseModel):
    resource_id: str
    resource_name: str
    resource_group: str | None = None
    service_name: str | None = None
    region: str | None = None
    currency: str
    total_cost: float


class CostVariationResponse(BaseModel):
    month: date
    service_name: str
    currency: str
    total_cost: float
    previous_cost: float | None = None
    difference: float | None = None
    percentage_change: float | None = None
    cost_status: str


class EnvironmentCostResponse(BaseModel):
    environment: str
    currency: str
    total_cost: float
    resources_count: int