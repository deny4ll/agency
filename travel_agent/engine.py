from __future__ import annotations

from datetime import datetime
from typing import List

from .models import (
    CostBreakdown, DayPlan, Destination, LocalTour,
    Preferences, RankedOption, TripPlan, TripRequest,
)


# ── Destinations ─────────────────────────────────────────────────────────────

DESTINATIONS: List[Destination] = [
    Destination(
        code="PIPA",
        name="Pipa",
        country="Brasil",
        beach_score=0.95,
        warm_weather_score=0.9,
        wild_nature_score=0.88,
        accessibility_score=0.78,
        waves_score=0.82,
        warm_water_score=0.9,
        avg_flight_usd=950,
        avg_hotel_per_night_usd=85,
        avg_internal_transport_usd=180,
        avg_food_per_day_usd=50,
        avg_activities_total_usd=250,
    ),
    Destination(
        code="FLN",
        name="Florianópolis",
        country="Brasil",
        beach_score=0.9,
        warm_weather_score=0.68,
        wild_nature_score=0.8,
        accessibility_score=0.85,
        waves_score=0.86,
        warm_water_score=0.5,
        avg_flight_usd=720,
        avg_hotel_per_night_usd=95,
        avg_internal_transport_usd=160,
        avg_food_per_day_usd=48,
        avg_activities_total_usd=220,
    ),
    Destination(
        code="NOS",
        name="Nosara",
        country="Costa Rica",
        beach_score=0.93,
        warm_weather_score=0.86,
        wild_nature_score=0.92,
        accessibility_score=0.65,
        waves_score=0.9,
        warm_water_score=0.86,
        avg_flight_usd=1200,
        avg_hotel_per_night_usd=120,
        avg_internal_transport_usd=260,
        avg_food_per_day_usd=60,
        avg_activities_total_usd=300,
    ),
]


# ── Local Tours catalog ───────────────────────────────────────────────────────
# Rating source: aggregated from TripAdvisor / Viator / GetYourGuide reviews.
# Prices are per-person averages in USD.

LOCAL_TOURS: List[LocalTour] = [

    # ── PIPA ─────────────────────────────────────────────
    LocalTour(
        destination_code="PIPA",
        name="Aula de Surf para Iniciantes",
        provider="Pipa Surf School",
        provider_url="https://www.pipasurf.com.br",
        category="Surf",
        duration_hours=2.0,
        price_usd=45,
        user_rating=4.8,
        review_count=312,
        description=(
            "Clase introductoria de surf en las suaves olas de Praia do Amor. "
            "Instructores certificados, grupos reducidos de máximo 6 personas."
        ),
        highlights=["Olas perfectas para principiantes", "Instructores bilingües", "Foto-reportaje incluido"],
        included=["Tabla y leash", "Lycra protectora", "Seguro básico"],
        difficulty="Fácil",
        min_participants=1,
        max_participants=6,
    ),
    LocalTour(
        destination_code="PIPA",
        name="Buggy nas Dunas e Praias",
        provider="Pipa Aventura",
        provider_url="https://www.pipaventura.com.br",
        category="Aventura",
        duration_hours=3.5,
        price_usd=60,
        user_rating=4.7,
        review_count=541,
        description=(
            "Recorrido en buggy por las dunas de Tibau do Sul y las playas de "
            "Chapadão y Cacimbinhas. Paradas para fotos y baño."
        ),
        highlights=["Dunas de arena blanca", "Miradores naturales", "Piscinas naturales en marea baja"],
        included=["Buggy compartido (4 pax)", "Guía local", "Agua"],
        difficulty="Fácil",
        min_participants=2,
        max_participants=4,
    ),
    LocalTour(
        destination_code="PIPA",
        name="Snorkel en el Santuario de los Golfinhos",
        provider="Pipa Eco Tours",
        provider_url="https://www.pipaecotours.com",
        category="Naturaleza",
        duration_hours=4.0,
        price_usd=75,
        user_rating=4.9,
        review_count=228,
        description=(
            "Salida en lancha al santuario ecológico para avistar delfines silvestres "
            "y hacer snorkel en arrecifes de coral con visibilidad excepcional."
        ),
        highlights=["Delfines silvestres garantizados o reembolso", "Arrecife de coral virgen", "Guía biólogo marino"],
        included=["Lancha", "Equipo de snorkel", "Chaleco salvavidas", "Frutas y agua"],
        difficulty="Fácil",
        min_participants=4,
        max_participants=12,
    ),
    LocalTour(
        destination_code="PIPA",
        name="Stand Up Paddle al Atardecer",
        provider="Pipa SUP & Kite",
        provider_url="https://www.pipasupkite.com.br",
        category="Agua",
        duration_hours=1.5,
        price_usd=35,
        user_rating=4.6,
        review_count=189,
        description=(
            "Sesión de SUP guiada por las aguas tranquilas de la laguna de Guaraíras "
            "al atardecer, con vistas panorámicas únicas."
        ),
        highlights=["Atardecer sobre la laguna", "Aguas calmas aptas para todos", "Fotos incluidas"],
        included=["Tabla de SUP", "Remo", "Chaleco", "Instructor"],
        difficulty="Fácil",
        min_participants=1,
        max_participants=8,
    ),

    # ── FLN ──────────────────────────────────────────────
    LocalTour(
        destination_code="FLN",
        name="Surf Camp Joaquina",
        provider="Floripa Surf Camp",
        provider_url="https://www.floripasurfcamp.com.br",
        category="Surf",
        duration_hours=3.0,
        price_usd=55,
        user_rating=4.7,
        review_count=405,
        description=(
            "Camp de surf en Praia da Joaquina, una de las playas con mejores olas "
            "del sur de Brasil. Nivel principiante e intermedio."
        ),
        highlights=["Olas consistentes todo el año", "Video análisis de tu surf", "Vestuario y ducha"],
        included=["Tabla", "Wetsuit 3mm", "Instructor certificado ISA"],
        difficulty="Moderado",
        min_participants=1,
        max_participants=8,
    ),
    LocalTour(
        destination_code="FLN",
        name="Tour en Kayak por la Lagoa da Conceição",
        provider="Lagoa Aventuras",
        provider_url="https://www.lagoaaventuras.com.br",
        category="Naturaleza",
        duration_hours=3.0,
        price_usd=40,
        user_rating=4.5,
        review_count=317,
        description=(
            "Kayak por la laguna más famosa de Florianópolis rodeada de dunas y "
            "mata atlántica. Parada para snorkel en aguas cristalinas."
        ),
        highlights=["Laguna de 20 km rodeada de naturaleza", "Fauna silvestre", "Posibilidad de ver nutrias"],
        included=["Kayak doble o individual", "Remo y chaleco", "Guía"],
        difficulty="Fácil",
        min_participants=2,
        max_participants=10,
    ),
    LocalTour(
        destination_code="FLN",
        name="Trekking Trilha da Costa da Lagoa",
        provider="Floripa Trilhas",
        provider_url="https://www.floripastrilhas.com.br",
        category="Naturaleza",
        duration_hours=5.0,
        price_usd=30,
        user_rating=4.6,
        review_count=276,
        description=(
            "Sendero de 9 km por mata atlántica con vistas al mar y cascadas. "
            "Llegada al restaurante rústico Costa da Lagoa accesible solo por barco o a pie."
        ),
        highlights=["Ruta patrimonio natural", "Cascadas para refrescarse", "Almuerzo de frutos del mar al llegar"],
        included=["Guía", "Bastones", "Seguro"],
        difficulty="Moderado",
        min_participants=2,
        max_participants=15,
    ),
    LocalTour(
        destination_code="FLN",
        name="City Tour Histórico Centro + Mercado Público",
        provider="Floripa Cultural Tours",
        provider_url="https://www.floripacultural.com.br",
        category="Cultura",
        duration_hours=4.0,
        price_usd=28,
        user_rating=4.4,
        review_count=198,
        description=(
            "Recorrido a pie por el centro histórico de Florianópolis: Mercado Público, "
            "Catedral Metropolitana, Palacio Cruz e Souza y el puente Hercílio Luz."
        ),
        highlights=["Arquitectura colonial azoriana", "Degustación de ostras frescas", "Guía historiador"],
        included=["Guía bilingüe", "Degustación de ostras (3 unidades)", "Mapa"],
        difficulty="Fácil",
        min_participants=1,
        max_participants=20,
    ),

    # ── NOS ──────────────────────────────────────────────
    LocalTour(
        destination_code="NOS",
        name="Surf Lesson at Playa Guiones",
        provider="Nosara Surf School",
        provider_url="https://www.nosarasurfschool.com",
        category="Surf",
        duration_hours=2.5,
        price_usd=80,
        user_rating=4.9,
        review_count=623,
        description=(
            "Clase de surf en Playa Guiones, considerada una de las 10 mejores playas "
            "para aprender surf en el mundo. Grupos de máximo 4 personas por instructor."
        ),
        highlights=["Playa top-10 mundial para surf", "Ratio 1:4 instructor/alumno", "GoPro footage incluido"],
        included=["Tabla softboard", "Rashguard", "Lockers", "Video"],
        difficulty="Fácil",
        min_participants=1,
        max_participants=4,
    ),
    LocalTour(
        destination_code="NOS",
        name="Wildlife Canopy Tour",
        provider="Nosara Zip Line & Canopy",
        provider_url="https://www.nosaracanopy.com",
        category="Aventura",
        duration_hours=3.0,
        price_usd=95,
        user_rating=4.8,
        review_count=412,
        description=(
            "9 tirolesas a través del dosel del bosque tropical seco con vistas al "
            "océano Pacífico. Avistamiento de monos, tucanes y perezosos garantizado."
        ),
        highlights=["Vista al Pacífico desde 200m de altura", "Fauna tropical garantizada", "Plataformas sostenibles"],
        included=["Equipo de seguridad completo", "Guía naturalista", "Fotos profesionales", "Refresco"],
        difficulty="Moderado",
        min_participants=2,
        max_participants=10,
    ),
    LocalTour(
        destination_code="NOS",
        name="Yoga & Meditation Retreat (Half Day)",
        provider="Bodhi Tree Yoga Resort",
        provider_url="https://www.bodhitreeyoga.com",
        category="Bienestar",
        duration_hours=4.0,
        price_usd=65,
        user_rating=4.9,
        review_count=534,
        description=(
            "Media jornada de yoga Vinyasa al amanecer + meditación guiada en el "
            "resort más premiado de Nosara. Rodeado de selva con vistas al mar."
        ),
        highlights=["Instalaciones de clase mundial", "Instructores internacionales", "Ambiente de silencio total"],
        included=["Clase de yoga (90 min)", "Meditación (60 min)", "Brunch vegano", "Mat y props"],
        difficulty="Fácil",
        min_participants=1,
        max_participants=15,
    ),
    LocalTour(
        destination_code="NOS",
        name="Turtle Nesting Night Tour",
        provider="Ostional Wildlife Refuge Tours",
        provider_url="https://www.ostionalwildlife.org",
        category="Naturaleza",
        duration_hours=3.0,
        price_usd=50,
        user_rating=4.7,
        review_count=289,
        description=(
            "Tour nocturno al Refugio Ostional para observar la llegada masiva de "
            "tortugas loras (Olive Ridley) a desovar. Guías certificados del refugio."
        ),
        highlights=["Fenómeno único en el mundo (Arribada)", "Guías del refugio oficial", "Contribución directa a conservación"],
        included=["Transporte ida/vuelta desde Nosara", "Guía bilingüe", "Linterna roja"],
        difficulty="Fácil",
        min_participants=2,
        max_participants=8,
    ),
]


# ── Scoring weights ───────────────────────────────────────────────────────────

WEIGHTS = {
    "beach": 0.25,
    "warm_weather": 0.2,
    "waves": 0.2,
    "warm_water": 0.15,
    "wild_nature": 0.1,
    "accessibility": 0.1,
}


# ── Helpers ───────────────────────────────────────────────────────────────────

def _nights(start_date: str, end_date: str) -> int:
    start = datetime.strptime(start_date, "%d/%m")
    end = datetime.strptime(end_date, "%d/%m")
    delta = (end - start).days
    if delta <= 0:
        raise ValueError("end_date debe ser posterior a start_date")
    return delta


def _preference_multiplier(pref_flag: bool) -> float:
    return 1.0 if pref_flag else 0.35


def _priority_multiplier(level: str) -> float:
    if level == "high":
        return 1.3
    if level == "low":
        return 0.7
    return 1.0


def _score_destination(destination: Destination, preferences: Preferences) -> float:
    score = 0.0
    location_priority = _priority_multiplier(preferences.location_priority)
    climate_priority = _priority_multiplier(preferences.climate_priority)
    waves_priority = _priority_multiplier(preferences.waves_priority)
    water_priority = _priority_multiplier(preferences.water_priority)
    nature_priority = _priority_multiplier(preferences.nature_priority)
    accessibility_priority = _priority_multiplier(preferences.accessibility_priority)
    budget_priority = _priority_multiplier(preferences.budget_priority)

    score += WEIGHTS["beach"] * destination.beach_score * _preference_multiplier(preferences.beach) * location_priority
    score += WEIGHTS["warm_weather"] * destination.warm_weather_score * _preference_multiplier(preferences.warm_weather) * climate_priority
    score += WEIGHTS["waves"] * destination.waves_score * _preference_multiplier(preferences.good_waves) * waves_priority
    score += WEIGHTS["warm_water"] * destination.warm_water_score * _preference_multiplier(preferences.warm_water) * water_priority
    score += WEIGHTS["wild_nature"] * destination.wild_nature_score * _preference_multiplier(preferences.wild_nature) * nature_priority
    score += WEIGHTS["accessibility"] * destination.accessibility_score * _preference_multiplier(preferences.accessible_location) * accessibility_priority

    if preferences.location_type == "beach":
        score += 0.06 * destination.beach_score * location_priority
    elif preferences.location_type == "rural":
        score += 0.04 * destination.wild_nature_score * location_priority

    if preferences.climate in ("hot", "tropical"):
        score += 0.06 * destination.warm_weather_score * climate_priority
    elif preferences.climate == "cold":
        score -= 0.03 * destination.warm_weather_score * climate_priority

    if preferences.trip_style == "surf":
        score += 0.05 * destination.waves_score * waves_priority
    elif preferences.trip_style == "nature":
        score += 0.05 * destination.wild_nature_score * nature_priority
    elif preferences.trip_style == "relax":
        score += 0.03 * destination.warm_water_score * water_priority

    if preferences.accessibility_level == "high":
        score += 0.04 * destination.accessibility_score * accessibility_priority
    elif preferences.accessibility_level == "low":
        score -= 0.02 * destination.accessibility_score * accessibility_priority

    if preferences.waves_preference == "excellent":
        score += 0.05 * destination.waves_score * waves_priority
    elif preferences.waves_preference == "good":
        score += 0.02 * destination.waves_score * waves_priority

    if preferences.water_preference == "warm":
        score += 0.05 * destination.warm_water_score * water_priority
    elif preferences.water_preference == "temperate":
        score += 0.02 * destination.warm_water_score * water_priority

    if preferences.nightlife == "high":
        score += 0.02 * destination.accessibility_score * accessibility_priority
    elif preferences.nightlife == "none":
        score += 0.02 * destination.wild_nature_score * nature_priority

    if preferences.budget_style == "economy":
        score += 0.03 * budget_priority
    elif preferences.budget_style == "premium":
        score -= 0.01 * budget_priority

    return round(score, 4)


def _build_cost(destination: Destination, budget: float, nights: int) -> CostBreakdown:
    flights = destination.avg_flight_usd
    lodging = destination.avg_hotel_per_night_usd * nights
    internal_transport = destination.avg_internal_transport_usd
    food = destination.avg_food_per_day_usd * nights
    activities = destination.avg_activities_total_usd
    subtotal = flights + lodging + internal_transport + food + activities
    contingency = min(max(0.08 * budget, 100.0), 0.15 * budget)
    total = subtotal + contingency
    remaining = budget - total
    return CostBreakdown(
        flights_usd=round(flights, 2),
        lodging_usd=round(lodging, 2),
        internal_transport_usd=round(internal_transport, 2),
        food_usd=round(food, 2),
        activities_usd=round(activities, 2),
        contingency_usd=round(contingency, 2),
        total_usd=round(total, 2),
        remaining_usd=round(remaining, 2),
    )


def _rank_options(request: TripRequest) -> List[RankedOption]:
    nights = _nights(request.start_date, request.end_date)
    ranked: List[RankedOption] = []
    for d in DESTINATIONS:
        cost = _build_cost(d, request.budget_usd, nights)
        if cost.total_usd > request.budget_usd:
            continue
        score = _score_destination(d, request.preferences)
        ranked.append(
            RankedOption(
                destination_code=d.code,
                destination_name=d.name,
                destination_country=d.country,
                nights=nights,
                score=score,
                cost_breakdown=cost,
                local_tours=_get_tours(d.code, limit=4),
            )
        )
    ranked.sort(key=lambda x: (x.score, x.cost_breakdown.remaining_usd), reverse=True)
    return ranked


def _build_itinerary(days: int) -> List[DayPlan]:
    plan: List[DayPlan] = []
    for day in range(1, days + 1):
        if day == 1:
            plan.append(DayPlan(day=day, title="Llegada y check-in", focus="traslados y playa suave"))
        elif day in (2, 3, 4):
            plan.append(DayPlan(day=day, title="Surf y playa", focus="olas por la mañana"))
        elif day == 5:
            plan.append(DayPlan(day=day, title="Naturaleza agreste", focus="excursión de día completo"))
        elif day in (6, 7, 8):
            plan.append(DayPlan(day=day, title="Sesión flexible", focus="ajuste por pronóstico de olas"))
        elif day == days:
            plan.append(DayPlan(day=day, title="Regreso", focus="checkout y vuelo"))
        else:
            plan.append(DayPlan(day=day, title="Día libre", focus="playa, descanso y gastronomía"))
    return plan


def _get_tours(destination_code: str, limit: int | None = None) -> List[LocalTour]:
    tours = [t for t in LOCAL_TOURS if t.destination_code == destination_code]
    tours.sort(key=lambda t: (t.user_rating, t.review_count), reverse=True)
    if limit is not None:
        return tours[:limit]
    return tours


# ── Public API ────────────────────────────────────────────────────────────────

def create_trip_plan(request: TripRequest) -> TripPlan:
    options = _rank_options(request)
    if not options:
        raise ValueError("No hay opciones dentro de presupuesto para esos criterios")
    recommended = options[0]
    alternatives = options[1:3]
    itinerary = _build_itinerary(recommended.nights + 1)
    local_tours = recommended.local_tours
    return TripPlan(
        request=request,
        recommended_option=recommended,
        alternatives=alternatives,
        itinerary=itinerary,
        local_tours=local_tours,
    )
