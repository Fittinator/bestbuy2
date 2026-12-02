# Best Buy 2.0

Eine Erweiterung des Best-Buy-Lernprojekts mit besonderen Produkttypen,
Rabattaktionen, Properties, Operatoren und automatisierten Tests.

## Starten

Python 3 installieren, das Repository klonen und im Projektordner starten:

```bash
python main.py
```

Das Menü zeigt Produkte und Gesamtbestand an und ermöglicht Bestellungen.
Eine leere Produktnummer schließt die Zusammenstellung einer Bestellung ab.
Der Gesamtbetrag wird anschließend berechnet. Ungültige Bestellungen verändern
keinen Bestand. Mehrere Zeilen desselben Produkts werden zusammengefasst,
bevor Rabatte und Mengenlimits geprüft werden.

## Funktionen

- `Product`: physische Produkte mit validierten Preisen und Beständen.
- `NonStockedProduct`: digitale Produkte; Bestand bleibt immer null.
- `LimitedProduct`: zusätzliche Höchstmenge pro vollständiger Bestellung.
- `SecondHalfPrice`: jedes zweite Stück kostet die Hälfte.
- `ThirdOneFree`: jedes dritte Stück ist kostenlos.
- `PercentDiscount`: prozentualer Rabatt, beispielsweise 30 Prozent.

Jedes Produkt hat höchstens eine aktive Promotion. Mit
`product.promotion = None` lässt sie sich entfernen. Dieselbe Promotion kann
mehreren Produkten zugewiesen werden.

## Properties und Operatoren

`name`, `price`, `quantity`, `active` und `promotion` lassen sich als Properties
verwenden. Beispielsweise löst `product.price = -100` einen `ValueError` aus.
Die ursprünglichen Getter, Setter und `show()` bleiben zur Kompatibilität
verfügbar; das Menü verwendet `print(product)`.

- `first_product > second_product` vergleicht Preise.
- `product in shop` prüft die Mitgliedschaft im Sortiment.
- `first_shop + second_shop` erzeugt einen neuen Store mit beiden Sortimenten.
  Die Produktobjekte werden dabei geteilt und nicht kopiert; gemeinsame
  Produkte erscheinen nur einmal im neuen Sortiment.

## Tests

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

Die Tests prüfen Produkte, ungültige Eingaben, Bestände, Mengenlimits,
Rabattgruppen, Properties, Operatoren und den interaktiven Menüablauf.
Auf Systemen mit dem Befehlsnamen `python3` kann dieser anstelle von `python`
verwendet werden. Das laufende Programm benötigt keine externen Pakete;
`pytest` wird nur für die Tests benötigt.

`.pylintrc` berücksichtigt das vorgegebene Design: Promotions haben bewusst
nur eine öffentliche Berechnungsmethode, und Produkte besitzen fünf validierte
Properties mit zugehörigen internen Attributen.
