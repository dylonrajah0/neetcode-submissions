class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:


        i = 0
        while i < len(triplets) and (
                triplets[i][0] > target[0] or
                triplets[i][1] > target[1] or
                triplets[i][2] > target[2]):

                i += 1

        if i == len(triplets):
            return False



        currTrip = [triplets[i][0], triplets[i][1], triplets[i][2]]

        if currTrip == target:
                return True

        for i in range(1, len(triplets)):

            if triplets[i][0] > target[0] or triplets[i][1] > target[1] or triplets[i][2] > target[2]:
                print("Skipping:", triplets[i])
                continue


            currTrip[0] = max(currTrip[0],triplets[i][0])
            currTrip[1] = max(currTrip[1], triplets[i][1])
            currTrip[2] = max(currTrip[2], triplets[i][2])

            if currTrip == target:
                return True

        return False       