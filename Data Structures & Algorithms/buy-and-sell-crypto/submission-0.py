class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        cheapest=10000
        max_profit=0
        profit=0


        for i in range(len(prices)):
            if prices[i]<cheapest:
                cheapest=prices[i]
            profit=prices[i]-cheapest    
            if max_profit<profit:
                max_profit=profit    
            print(profit)

        return max_profit    



 
                  
        