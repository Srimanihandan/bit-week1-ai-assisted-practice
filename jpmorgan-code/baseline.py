"""A practice exercise for distributing donated school kits."""
def allocate(requests, stock):
    if stock < 0 or any(n < 0 for n in requests):
        raise ValueError("Counts cannot be negative")
    issued = []
    for request in requests:
        amount = min(request, stock)
        issued.append(amount)
        stock -= amount
    unmet = sum(requests) - sum(issued)
    return issued, stock, unmet

if __name__ == "__main__":
    requests, stock = [3, 4, 5], 9
    issued, left, unmet = allocate(requests, stock)
    print("School requests:", requests)
    print("Starting stock:", stock)
    print("Kits issued by school:", issued)
    print("Stock left:", left)
    print("Unmet demand:", unmet)
