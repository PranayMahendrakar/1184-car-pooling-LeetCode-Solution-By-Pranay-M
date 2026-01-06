class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        # Difference array approach
        changes = [0] * 1001
        
        for num_passengers, from_loc, to_loc in trips:
            changes[from_loc] += num_passengers
            changes[to_loc] -= num_passengers
        
        current = 0
        for change in changes:
            current += change
            if current > capacity:
                return False
        
        return True