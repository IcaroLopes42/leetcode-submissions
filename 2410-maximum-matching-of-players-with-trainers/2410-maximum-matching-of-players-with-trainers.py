class Solution:
    def matchPlayersAndTrainers(self, players: list[int], trainers: list[int]) -> int:

        players.sort()
        trainers.sort()

        n = len(players)
        m = len(trainers)

        j = 0
        count = 0

        for p in players:
            while j < m and trainers[j] < p:
                j += 1
            if j == m:
                break

            count += 1
            j += 1
            
        return count