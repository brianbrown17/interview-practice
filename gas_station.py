class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        net = [0 for i in range(len(gas))]
        max_index = -1
        max_net = -1
        total_net = 0

        for i in range(len(net)):
            net[i] = gas[i] - cost[i-1]
            if net[i] > max_net:
                max_index = i
                max_net = net[i]
            total_net += net[i]
        
        if total_net < 0:
            return -1
        if max_index - 1 < 0:
            return len(net) - max_index - 1
        return max_index - 1
            
        
        # gas = [1,2,3,4,5]
        # cost= [3,4,5,1,2]

        # [-1, -1, -1, -1, 4]

        # save the max_index and max value
