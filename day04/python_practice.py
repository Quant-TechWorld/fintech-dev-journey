from collections import Counter
symbols = ["RELIANCE", "TCS","TCS", "INFY", "WIPRO", "HDFC"]
print(Counter(symbols))

prices = [100, 250, 80, 400, 150, 90, 300]


def solution(prices):
    result={}
    for price in prices:
        if price in result:
            result[price] += 1
        else:
            result[price] = 1
    return result
        
    
# print(solution(["RELIANCE", "TCS","TCS", "INFY", "WIPRO", "HDFC"]))