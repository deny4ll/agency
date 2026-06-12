from __future__ import annotations

from typing import List, Optional, Literal
from pydantic import BaseModel, Field


class Preferences(BaseModel):
    beach: bool = True
    warm_weather: bool = True
    wild_nature: bool = True
    accessible_location: bool = True
    good_waves: bool = True
    warm_water: bool = True
    location_type: Literal["beach", "mountain", "city", "rural", "mixed"] = "beach"
    climate: Literal["hot", "tropical", "mild", "cold"] = "hot"
    trip_style: Literal["relax", "adventure", "surf", "nature", "culture", "mixed"] = "surf"
    accessibility_level: Literal["high", "medium", "low"] = "high"
    nightlife: Literal["none", "low", "medium", "high"] = "low"
    budget_style: Literal["economy", "balanced", "premium"] = "balanced"
    water_preference: Literal["warm", "temperate", "any"] = "warm"
    waves_preference: Literal["excellent", "good", "any"] = "good"
    accommodation_type: Literal["hotel", "hostel", "apartment", "resort", "any"] = "hotel"
    transport_preference: Literal["direct", "few_stops", "any"] = "few_stops"
    location_priority: Literal["high", "medium", "low"] = "medium"
    climate_priority: Literal["high", "medium", "low"] = "medium"
    waves_priority: Literal["high", "medium", "low"] = "medium"
    water_priority: Literal["high", "medium", "low"] = "medium"
    nature_priority: Literal["high", "medium", "low"] = "medium"
    accessibility_priority: Literal["high", "medium", "low"] = "medium"
    budget_priority: Literal["high", "medium", "low"] = "medium"


class TripRequest(BaseModel):
    budget_usd: float = Field(gt=0)
    start_date: str
    end_date: str
    origin: str
    preferences: Preferences


class Destination(BaseModel):
    code: str
    name: str
    country: str
    beach_score: float
    warm_weather_score: float
    wild_nature_score: float
    accessibility_score: float
    waves_score: float
    warm_water_score: float
    avg_flight_usd: float
    avg_hotel_per_night_usd: float
    avg_internal_transport_usd: float
    avg_food_per_day_usd: float
    avg_activities_total_usd: float


class CostBreakdown(BaseModel):
    flights_usd: float
    lodging_usd: float
    internal_transport_usd: float
    food_usd: float
    activities_usd: float
    contingency_usd: float
    total_usd: float
    remaining_usd: float


class RankedOption(BaseModel):
    destination_code: str
    destination_name: str
    destination_country: str
    nights: int
    score: float
    cost_breakdown: CostBreakdown
    local_tours: List["LocalTour"] = Field(default_factory=list)


class DayPlan(BaseModel):
    day: int
    title: str
    focus: str


# ── Local Tours ──────────────────────────────────────────────────────────────

class LocalTour(BaseModel):
    """A recommended local tour / activity for a destination."""
    destination_code: str
    name: str
    provider: str
    provider_url: str
    category: str               # e.g. "Surf", "Naturaleza", "Cultura"
    duration_hours: float
    price_usd: float
    user_rating: float = Field(ge=0.0, le=5.0)   # 0–5 stars
    review_count: int
    description: str
    highlights: List[str]
    included: List[str]         # what's included in the price
    difficulty: str             # "Fácil" | "Moderado" | "Difícil"
    min_participants: int = 1
    max_participants: Optional[int] = None


# ── Trip Plan ────────────────────────────────────────────────────────────────

class TripPlan(BaseModel):
    request: TripRequest
    recommended_option: RankedOption
    alternatives: List[RankedOption]
    itinerary: List[DayPlan]
    local_tours: List[LocalTour] = []
