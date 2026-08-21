import unittest
import sys
import types

fake_x_selenium = types.ModuleType("services.x_selenium")
fake_x_selenium.optimize_recommendation_for_x = lambda text, available: text
sys.modules["services.x_selenium"] = fake_x_selenium
from services import gasolina_scraper as scraper


class PrecioilCheapestParserTests(unittest.TestCase):
    def test_parses_first_station_from_each_requested_fuel_card(self):
        html = """
        <div class="fuel-grid">
          <article class="fuel-card fuel-card--gasolina95">
            <h3 class="fuel-card__title">Gasolina 95</h3>
            <a class="fuel-best" href="/estaciones/estacion.php?id=1">
              <span class="station-name">1. FAMILY ENERGY</span>
              <span class="station-address">RONDA CANAL IMPERIAL, 8</span>
              <strong class="fuel-best__price">1,509 €/l</strong>
            </a>
            <a class="price-row"><span class="station-name">SEGUNDA</span></a>
          </article>
          <article class="fuel-card fuel-card--diesel">
            <h3 class="fuel-card__title">Diésel</h3>
            <a class="fuel-best" href="/estaciones/estacion.php?id=2">
              <span class="station-name">PLENERGY</span>
              <span class="station-address">AVENIDA DE LA DIAGONAL, 12</span>
              <strong class="fuel-best__price">1,679 €/l</strong>
            </a>
          </article>
          <article class="fuel-card fuel-card--gasolina98">
            <h3 class="fuel-card__title">Gasolina 98</h3>
            <a class="fuel-best" href="/estaciones/estacion.php?id=3">
              <span class="station-name">FAMILY ENERGY</span>
              <span class="station-address">RONDA CANAL IMPERIAL, 8</span>
              <strong class="fuel-best__price">1,559 €/l</strong>
            </a>
          </article>
          <article class="fuel-card fuel-card--dieselpremium">
            <h3 class="fuel-card__title">Diésel +</h3>
            <a class="fuel-best" href="/estaciones/estacion.php?id=4">
              <span class="station-name">BALLENOIL</span>
              <span class="station-address">PASEO ECHEGARAY, 99</span>
              <strong class="fuel-best__price">1,769 €/l</strong>
            </a>
          </article>
        </div>
        """

        result = scraper._parse_cheapest_block(html)

        self.assertEqual(set(result), set(scraper.FUEL_ORDER))
        self.assertEqual(result["Gasolina 95 E5"]["precio"], "1,509 €")
        self.assertEqual(result["Gasolina 95 E5"]["estacion"], "FAMILY ENERGY")
        self.assertEqual(
            result["Gasolina 95 E5"]["url"],
            "https://precioil.es/estaciones/estacion.php?id=1",
        )
        self.assertEqual(result["Gasoleo Premium"]["estacion"], "BALLENOIL")


class PrecioilStationParserTests(unittest.TestCase):
    def test_parses_station_fuel_articles_and_elevated_decimal(self):
        html = """
        <section id="presubtabla">
          <article class="flex-item">
            <div class="header">Diesel A</div>
            <div class="data">1,67<span class="elevate">9</span><span class="eurosl"></span></div>
          </article>
          <article class="flex-item">
            <div class="header">Diesel +</div>
            <div class="data">1,77<span class="elevate">9</span></div>
          </article>
          <article class="flex-item">
            <div class="header">E5 95</div>
            <div class="data">1,50<span class="elevate">9</span></div>
          </article>
          <article class="flex-item">
            <div class="header">E5 98</div>
            <div class="data">1,55<span class="elevate">9</span></div>
          </article>
        </section>
        """

        self.assertEqual(
            scraper._parse_station_block(html),
            {
                "Gasoleo A": "1,679 €",
                "Gasoleo Premium": "1,779 €",
                "Gasolina 95 E5": "1,509 €",
                "Gasolina 98 E5": "1,559 €",
            },
        )


class PrecioilConfigurationTests(unittest.TestCase):
    def test_uses_requested_precioil_urls_without_spain_source(self):
        self.assertEqual(scraper.URL_ZGZA, "https://precioil.es/gasolineras-zaragoza")
        self.assertEqual(
            scraper.URLS_TOP,
            {
                "Family Energy": "https://precioil.es/estaciones/estacion.php?id=11519",
                "Bonarea": "https://precioil.es/estaciones/estacion.php?id=13290",
                "CostCo": "https://precioil.es/estaciones/estacion.php?id=16078",
                "GasExpress": "https://precioil.es/estaciones/estacion.php?id=16494",
            },
        )
        self.assertFalse(hasattr(scraper, "URL_SPAIN"))
        self.assertFalse(hasattr(scraper, "fetch_spain_cheapest"))


if __name__ == "__main__":
    unittest.main()
