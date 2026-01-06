class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        # Use a difference array approach
        # Max location is 1000 according to constraints
        diff = [0] * 1001
        
        for numPassengers, from_loc, to_loc in trips:
            diff[from_loc] += numPassengers
            diff[to_loc] -= numPassengers
        
        # Calculate prefix sum (current passengers at each location)
        current = 0
        for change in diff:
            current += change
            if current > capacity:
                return False
        
        return True