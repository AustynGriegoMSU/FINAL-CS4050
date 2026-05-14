'''
Final Exam - CS4050
Austyn Griego
05/14/2026

#1 [30 points]
LeetCode 389: Find the Difference
Hint: Hashing
'''
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        char_count = {}

        for ch in s:
            if ch in char_count:
                char_count[ch] += 1
            else:
                char_count[ch] = 1

        for ch in t:
            if ch not in char_count or char_count[ch] == 0:
                return ch
            else:
                char_count[ch] -= 1
                
        return ""
        
'''
#2 [30 points]
LeetCode 3394: Check if Grid can be Cut into Sections
Hint: Solution similar to LC56 Merge Intervals
'''
class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        x_intervals = []
        y_intervals = []
        
        for x1, y1, x2, y2 in rectangles:
            x_intervals.append([x1, x2])
            y_intervals.append([y1, y2])
        
        # Helper function: Merge intervals (similar to LC56 pattern)
        def merge_intervals(intervals):
            if not intervals:
                return []
            
            intervals.sort()
            merged = []
            prev = intervals[0]
            
            for i in range(1, len(intervals)):
                if intervals[i][0] < prev[1]:
                    prev[1] = max(prev[1], intervals[i][1])
                else:
                    merged.append(prev)
                    prev = intervals[i]
            
            merged.append(prev)
            return merged
        
        x_merged = merge_intervals(x_intervals)
        y_merged = merge_intervals(y_intervals)
        
        return len(x_merged) >= 3 or len(y_merged) >= 3

'''
#3 [30 points]
LeetCode 2101: Detonate the Maximum Bombs
Hint: BFS or DFS
'''
class Solution:
    def maximumDetonation(self, bombs: List[List[int]]) -> int:
        # Helper function to check if bomb i can detonate bomb j
        def can_detonate(i, j):
            x1, y1, r1 = bombs[i]
            x2, y2, r2 = bombs[j]
            dx = x1 - x2
            dy = y1 - y2
            return dx * dx + dy * dy <= r1 * r1

        # Helper function for DFS
        def dfs(bomb, visited):
            visited.add(bomb)
            count = 1
            for i in range(len(bombs)):
                if i not in visited and can_detonate(bomb, i):
                    count += dfs(i, visited)

            return count

        # Return the maximum count of detonated bombs by setting 1 bomb as the initial trigger
        max_count = 0

        for i in range(len(bombs)):
            max_count = max(max_count, dfs(i, set()))

        return max_count
        
'''
#4 [30 points]
LeetCode 2140: Solving Questions With Brainpower
Hint: Dynamic Programming
'''
class Solution:
    def mostPoints(self, questions: List[List[int]]) -> int:
        n = len(questions)
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            points, brainpower = questions[i]
            next_question = i + brainpower + 1
            
            # Solve question
            if next_question < n:
                take = points + dp[next_question]
            else:
                take = points
            
            # Skip question
            skip = dp[i + 1]
            
            # Best option
            dp[i] = max(take, skip)

        return dp[0]