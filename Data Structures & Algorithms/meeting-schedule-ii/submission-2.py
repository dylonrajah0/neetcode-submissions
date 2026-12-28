"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = []
        end = []

        for interval in intervals:
            start.append(interval.start)
            end.append(interval.end)

        start.sort()
        end.sort()

        count = 0
        maxCount = 0
        startIdx = 0
        endIdx = 0

        while startIdx < len(start):
            if start[startIdx] < end[endIdx]:
                count += 1
                startIdx += 1
                maxCount = max(maxCount, count)
            else:
                maxCount = max(maxCount, count)
                count -= 1
                endIdx += 1

        return maxCount