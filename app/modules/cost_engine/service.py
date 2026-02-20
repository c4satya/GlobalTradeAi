from app.integrations.shipping_client import ShippingClient
from app.integrations.tariff_client import TariffClient

class CostEngine:

    async def estimate(self, payload, hs_code):

        freight = await ShippingClient().get_freight(
            payload.origin,
            payload.destination_country,
            payload.quantity
        )

        import_duty = await TariffClient().get_import_duty(
            hs_code,
            payload.destination_country
        )

        total = payload.product_cost + freight + import_duty

        return {
            "freight": freight,
            "import_duty": import_duty,
            "total_estimated_cost": total
        }
