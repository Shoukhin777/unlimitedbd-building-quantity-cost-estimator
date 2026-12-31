# Building Quantity Cost Estimator

Turn a list of building quantities and local prices into a cost, with waste and a reserve.

**Created and owned by Shoukhin.** Python 3.10 or later, standard library only. Works offline.

A quick cost from your own quantities and your own local prices. It adds waste, sorts the items by cost, and shows which ones matter most.

    python tool.py example.json

```json
{
  "items": [
    {
      "name": "Bricks",
      "unit": "piece",
      "quantity_with_waste": 8400,
      "cost": 1008,
      "share_percent": 66.1
    },
    {
      "name": "Cement",
      "unit": "bag",
      "quantity_with_waste": 60,
      "cost": 330,
      "share_percent": 21.6
    },
    {
      "name": "Paint",
      "unit": "litre",
      "quantity_with_waste": 44,
      "cost": 187,
      "share_percent": 12.3
    }
  ],
  "subtotal": 1525,
  "reserve": 152.5,
  "total": 1677.5
}
```

## The file

```json
{
  "reserve_percent": 10,
  "items": [
    {
      "name": "Bricks",
      "unit": "piece",
      "quantity": 8000,
      "unit_price": 0.12,
      "waste_percent": 5
    },
    {
      "name": "Cement",
      "unit": "bag",
      "quantity": 60,
      "unit_price": 5.5
    },
    {
      "name": "Paint",
      "unit": "litre",
      "quantity": 40,
      "unit_price": 4.25,
      "waste_percent": 10
    }
  ]
}
```

- `waste_percent` is optional. It is what you buy on top for breakage and offcuts.
- `reserve_percent` is optional. It is added to the whole job for surprises.
- `unit` is only a label. The tool has no currency: the total is in whatever your prices are in.

The prices in the example are invented. Use what your shop really charges.

## Limits

It multiplies and adds what you give it. It does not know market prices, labour rates or tax, and it is not a quotation.

## Tests

    python -m unittest -v

The tests run on Linux and Windows with Python 3.10 and 3.13.

## License

MIT

#architecture #bim #python #opensource #unlimitedbdlabs #automation
