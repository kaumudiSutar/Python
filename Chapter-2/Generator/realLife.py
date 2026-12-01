def atm():
    yield 500
    yield 500
    yield 500

for money in atm():
    print("Collect your money:", money)