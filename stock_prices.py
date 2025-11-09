def get_max_profit(prices):
    if len(prices) <= 1:
        return 0

    highest = prices[-1]
    maximum = 0
    i = len(prices) - 2
    while i >= 0:
        diff = highest - prices[i]
        maximum = max(maximum, diff)
        highest = max(highest, prices[i])
        i -= 1
    return maximum


if __name__ == '__main__':
    input_prices = [9, 2, 4, 3, 8, 5]
    print(get_max_profit(input_prices))




class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        highest = -1

        for i in reversed(range(0,len(prices))):
            highest = max(highest, prices[i])
            profit = highest - prices[i]
            maxProfit = max(maxProfit, profit)

        return maxProfit