def evaluate(data):
    if not isinstance(data,dict) or set(data) != {'items'}: raise ValueError("fields")
    items = data['items']
    from decimal import Decimal
    total=Decimal(0)
    for q,p in items:
        q,p=Decimal(str(q)),Decimal(str(p))
        if not q.is_finite() or not p.is_finite() or min(q,p)<0: raise ValueError('cost')
        total+=q*p
    return {'total':str(total)}
