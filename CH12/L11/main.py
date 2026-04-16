def purchase_item(price, gold_available):
    if gold_available >= price:
        troco = gold_available - price
        return troco
    else:
        raise Exception("not enough gold")
        
