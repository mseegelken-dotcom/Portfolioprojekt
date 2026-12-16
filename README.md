# Vorhersage des Stromverbrauchs in Baden-Württemberg und Analyse der Einflussfaktoren
## Untersuchungsraum
Eine zuverlässige Quelle für stündliche Werte des Stromverbrauchs sind die Daten der Übertragungsnetzbetreiber,
die man auf der Seite der Bundesnetzagentur herunterladen kann. Das Gebiet der TransnetBW ist nahezu deckungsgleich mit
Baden-Württemberg. Dadurch lassen sich hier die Einflussfaktoren genauer untersuchen, da innerhalb des Gebiets Unterschiede 
(Wetter, Feiertage) geringer sind. 
# Stromverbrauch & Wettereinflüsse in Baden-Württemberg (TransnetBW 2020–2025)

Explorative Datenanalyse (EDA) des Zusammenhangs zwischen stündlicher Netzlast, Residuallast und regionalen Wetterdaten in der Regelzone der TransnetBW für den Zeitraum 2020 bis 2025.

## Datenquellen & Methodik
- **Netzlast & Residuallast:** Stündliche Marktdaten der Bundesnetzagentur ([SMARD.de](https://smard.de)) für die Regelzone TransnetBW (2020–2025).
- **Wetterdaten:** Stündliche DWD-Messdaten über die [Bright Sky API](https://brightsky.dev) für vier klimarepräsentative Regionen in Baden-Württemberg:
  - Rheinebene (Karlsruhe)
  - Neckartal (Stuttgart)
  - Schwäbische Alb (Stötten)
  - Bodensee (Friedrichshafen)
- **Datenpipeline:** Automatisierter API-Abruf per Python-Skript (`fetch_weather.py`), Bereinigung von Zeitumstellungs-Duplikaten und Verknüpfung zu einem lückenlosen Gesamtdatensatz (52.464 Stunden).

## Erste Erkenntnisse (Zwischenstand)
- **Temperaturabhängigkeit:** Deutlicher U-förmiger Zusammenhang zwischen Außentemperatur und Netzlast (Heizlastanstieg unterhalb von 15 °C, Kühllasteffekt oberhalb von 25 °C) bei klarer Trennung zwischen Werktagen und Wochenenden.
- **Tages- & Wochenprofile:** Ausgeprägte Morgenrampe an Werktagen (05:00–09:00 Uhr), früherer Lastabfall am Freitagnachmittag sowie deutliche Abendspitze im Winter.
- **Erneuerbare & Residuallast:** Starke „Duck Curve“ im Sommerhalbjahr durch Photovoltaik-Einspeisung; zunehmende Stunden mit negativer Residuallast (regionaler EE-Überschuss).
- **Kalte Dunkelflaute & Saisonalität:** Im Kernwinter (Nov–Feb) korrelieren Kälte und Windstille positiv (stabile Kältehochs). Eine Dreiteilung in *Kernwinter*, *Übergangszeit* und *Sommer* trennt Heiz- und Solareffekte deutlich sauberer als klassische Halbjahre.

## Projektstruktur
- `fetch_weather.py` – Skript zum automatisierten Abruf der DWD-Wetterdaten (2020–2025)
- `analyse.ipynb` – Datenbereinigung, EDA und Visualisierungen
- `data/` – Rohdaten und zusammengeführter Analysedatensatz
