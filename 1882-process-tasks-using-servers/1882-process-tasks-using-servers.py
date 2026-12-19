import heapq

class Solution(object):
    def assignTasks(self, servers, tasks):

        available = []
        busy = []

        for i in range(len(servers)):
            heapq.heappush(available, (servers[i], i))

        result = []
        time = 0

        for i in range(len(tasks)):

            time = max(time, i)

            while busy and busy[0][0] <= time:
                freeTime, weight, index = heapq.heappop(busy)
                heapq.heappush(available, (weight, index))

            if not available:
                time = busy[0][0]

                while busy and busy[0][0] <= time:
                    freeTime, weight, index = heapq.heappop(busy)
                    heapq.heappush(available, (weight, index))

            weight, index = heapq.heappop(available)

            result.append(index)

            heapq.heappush(
                busy,
                (time + tasks[i], weight, index)
            )

        return result