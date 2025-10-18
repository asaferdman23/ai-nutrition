"""Ordering provider services for deep-link and partner API integration"""
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from urllib.parse import urlencode
import sys
sys.path.append("../../packages/shared/src")
from pydantic_schemas import OrderSuggestion, ProviderType, EstimatedMacros


class OrderingProvider(ABC):
    """Abstract base class for ordering providers"""

    @abstractmethod
    def get_suggestions(
        self,
        location: str,
        budget: float | None,
        macro_targets: Dict[str, float],
        cuisine_preferences: List[str] | None,
        meal_type: str | None,
    ) -> List[OrderSuggestion]:
        """Get order suggestions for the given parameters"""
        pass


class DeepLinkProvider(OrderingProvider):
    """
    Provider that generates deep links to ordering platforms.
    Uses URL schemes to open apps with pre-filled search parameters.
    """

    # Deep link URL schemes for various providers
    WOLT_SCHEME = "https://wolt.com/en/discovery"
    TENBIS_SCHEME = "https://www.10bis.co.il/next/search"
    UBER_EATS_SCHEME = "https://www.ubereats.com/search"

    def get_suggestions(
        self,
        location: str,
        budget: float | None,
        macro_targets: Dict[str, float],
        cuisine_preferences: List[str] | None,
        meal_type: str | None,
    ) -> List[OrderSuggestion]:
        """Generate deep link suggestions for multiple providers"""
        suggestions = []

        # Determine search query based on macro targets and preferences
        search_query = self._build_search_query(macro_targets, cuisine_preferences, meal_type)

        # Generate Wolt suggestion
        suggestions.append(self._create_wolt_suggestion(location, search_query, macro_targets, budget))

        # Generate TenBis suggestion
        suggestions.append(self._create_tenbis_suggestion(location, search_query, macro_targets, budget))

        return suggestions

    def _build_search_query(
        self,
        macro_targets: Dict[str, float],
        cuisine_preferences: List[str] | None,
        meal_type: str | None,
    ) -> str:
        """Build search query from preferences and macros"""
        # Prioritize cuisine preferences
        if cuisine_preferences and len(cuisine_preferences) > 0:
            return cuisine_preferences[0]

        # Fallback to meal type
        if meal_type:
            return meal_type

        # Heuristic based on macros
        protein_ratio = macro_targets["protein_g"] / max(macro_targets["calories"], 1) * 100

        if protein_ratio > 30:
            return "protein bowl"
        elif macro_targets["calories"] < 400:
            return "salad"
        else:
            return "healthy meal"

    def _create_wolt_suggestion(
        self,
        location: str,
        search_query: str,
        macro_targets: Dict[str, float],
        budget: float | None,
    ) -> OrderSuggestion:
        """Create Wolt deep link suggestion"""
        params = {
            "q": search_query,
        }
        deeplink_url = f"{self.WOLT_SCHEME}?{urlencode(params)}"

        # Estimate macros (simplified - in production, use actual menu data)
        estimated_macros = self._estimate_macros(macro_targets)

        return OrderSuggestion(
            provider=ProviderType.WOLT,
            deeplink_url=deeplink_url,
            restaurant_name=None,  # Not available in deep link mode
            dish_name=None,
            estimated_macros=estimated_macros,
            price_estimate=budget if budget else self._estimate_price(macro_targets["calories"]),
            currency="EUR",
            delivery_time_minutes=30,
        )

    def _create_tenbis_suggestion(
        self,
        location: str,
        search_query: str,
        macro_targets: Dict[str, float],
        budget: float | None,
    ) -> OrderSuggestion:
        """Create TenBis deep link suggestion"""
        params = {
            "term": search_query,
        }
        deeplink_url = f"{self.TENBIS_SCHEME}?{urlencode(params)}"

        estimated_macros = self._estimate_macros(macro_targets)

        return OrderSuggestion(
            provider=ProviderType.TENBIS,
            deeplink_url=deeplink_url,
            restaurant_name=None,
            dish_name=None,
            estimated_macros=estimated_macros,
            price_estimate=budget if budget else self._estimate_price(macro_targets["calories"]),
            currency="ILS",
            delivery_time_minutes=35,
        )

    def _estimate_macros(self, targets: Dict[str, float]) -> EstimatedMacros:
        """
        Estimate macros for suggested dish.
        In deep link mode, we return targets with ±10% variance.
        """
        return EstimatedMacros(
            calories=targets["calories"] * 1.05,  # Slight overestimate
            protein_g=targets["protein_g"] * 0.95,
            carbs_g=targets["carbs_g"] * 1.00,
            fat_g=targets["fat_g"] * 1.10,
        )

    def _estimate_price(self, calories: float) -> float:
        """Estimate price based on calories (rough heuristic)"""
        # Assume ~€0.01 per calorie (adjust based on local market)
        return round(calories * 0.012, 2)


class WoltPartnerProvider(OrderingProvider):
    """
    Provider using Wolt Partner API for precise menu data.
    This is a stub implementation - requires official API access.
    """

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key
        # TODO: Initialize HTTP client for Wolt API

    def get_suggestions(
        self,
        location: str,
        budget: float | None,
        macro_targets: Dict[str, float],
        cuisine_preferences: List[str] | None,
        meal_type: str | None,
    ) -> List[OrderSuggestion]:
        """
        Get suggestions using Wolt Partner API.

        TODO Implementation steps:
        1. Call Wolt API to get restaurants near location
        2. Fetch menus for each restaurant
        3. Filter dishes by macro targets and budget
        4. Return top matches with accurate nutritional data

        API endpoints (hypothetical):
        - GET /v1/venues?lat={lat}&lon={lon}
        - GET /v1/venues/{venue_id}/menu
        - POST /v1/orders (for direct ordering integration)
        """
        raise NotImplementedError(
            "Wolt Partner API integration requires official API access. "
            "Contact Wolt for partner credentials and implement using their API documentation."
        )


class TenBisPartnerProvider(OrderingProvider):
    """
    Provider using TenBis Partner API.
    This is a stub implementation - requires official API access.
    """

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key
        # TODO: Initialize HTTP client for TenBis API

    def get_suggestions(
        self,
        location: str,
        budget: float | None,
        macro_targets: Dict[str, float],
        cuisine_preferences: List[str] | None,
        meal_type: str | None,
    ) -> List[OrderSuggestion]:
        """
        Get suggestions using TenBis Partner API.

        TODO Implementation steps:
        1. Call TenBis API to search restaurants
        2. Filter by dietary requirements
        3. Match dishes to macro targets
        4. Return suggestions with deep links for ordering

        Note: TenBis API documentation is available to registered partners.
        """
        raise NotImplementedError(
            "TenBis Partner API integration requires official API access. "
            "Contact TenBis for partner credentials and implement using their API documentation."
        )


# Factory function for getting the appropriate provider
def get_ordering_provider(provider_type: str = "deeplink", api_key: str | None = None) -> OrderingProvider:
    """Get an ordering provider instance"""
    if provider_type == "deeplink":
        return DeepLinkProvider()
    elif provider_type == "wolt_partner":
        return WoltPartnerProvider(api_key)
    elif provider_type == "tenbis_partner":
        return TenBisPartnerProvider(api_key)
    else:
        raise ValueError(f"Unknown provider type: {provider_type}")
