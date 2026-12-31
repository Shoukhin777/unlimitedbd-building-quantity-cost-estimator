from decimal import Decimal


def number(value, name, positive=False, signed=False):
    """Read a JSON number exactly as written, so 0.1 + 0.2 is 0.3."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")
    value = Decimal(str(value))
    if not value.is_finite() or abs(value) > 10**12:
        raise ValueError(f"{name} is out of range")
    if positive and value <= 0:
        raise ValueError(f"{name} must be more than 0")
    if value < 0 and not signed:
        raise ValueError(f"{name} must not be negative")
    return value


def plain(value, digits=6):
    value = round(value, digits)
    return int(value) if value == int(value) else float(value)


def fields(data, required, optional=()):
    if not isinstance(data, dict):
        raise ValueError("the file must hold a JSON object")
    missing, extra = set(required) - set(data), set(data) - set(required) - set(optional)
    if missing:
        raise ValueError("missing: " + ", ".join(sorted(missing)))
    if extra:
        raise ValueError("unknown: " + ", ".join(sorted(map(str, extra))))


def evaluate(data):
    fields(data, ["items"], ["reserve_percent"])
    if not isinstance(data["items"], list) or not 1 <= len(data["items"]) <= 5000:
        raise ValueError("items must be a list of 1 to 5000 items")
    lines, seen = [], set()
    for item in data["items"]:
        fields(item, ["name", "quantity", "unit_price"], ["unit", "waste_percent"])
        name = item["name"]
        if not isinstance(name, str) or not name.strip() or name in seen:
            raise ValueError("every item needs its own name")
        seen.add(name)
        quantity = number(item["quantity"], f"quantity of {name!r}")
        price = number(item["unit_price"], f"unit_price of {name!r}")
        order = quantity * (1 + number(item.get("waste_percent", 0), f"waste_percent of {name!r}") / 100)
        lines.append((name, str(item.get("unit", "")), order, order * price))
    subtotal = sum(cost for *_, cost in lines)
    reserve = subtotal * number(data.get("reserve_percent", 0), "reserve_percent") / 100
    return {
        "items": [{"name": n, "unit": u, "quantity_with_waste": plain(q, 3), "cost": plain(c, 2),
                   "share_percent": plain(100 * c / subtotal, 1) if subtotal else 0}
                  for n, u, q, c in sorted(lines, key=lambda x: (-x[3], x[0]))],
        "subtotal": plain(subtotal, 2), "reserve": plain(reserve, 2), "total": plain(subtotal + reserve, 2)}
