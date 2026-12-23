class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        prices.sort()
        n=len(prices)
        count=0
        origional=money
        for i in range(n):
            if count>=2:
                return money
            if prices[i]<=money:
                money-=prices[i]
                count+=1
            else:
                if count==2:
                    return money
                else:
                    return origional
        return money

