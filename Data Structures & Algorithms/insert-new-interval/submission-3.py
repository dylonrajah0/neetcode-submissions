class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        

        i = 0
        while i < len(intervals):
            if newInterval[0] < intervals[i][0]:
                #print(newInterval[0])
                #print(intervals[i][0])
                break
            
            i += 1

        #print("""""")
        intervals.insert(i, newInterval)

        

        merged = [intervals[0]]

        for start, end in intervals[1:]:

            if start <= merged[-1][1]:
                merged[-1][1] = max(end, merged[-1][1])
            else:
                merged.append([start,end])


        return merged