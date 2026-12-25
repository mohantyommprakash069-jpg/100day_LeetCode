class Solution(object):
    def maxPoints(self, points):
        n = len(points)

        if n <= 2:
            return n

        result = 0

        for i in range(n):
            mp = {}
            same = 1
            x1, y1 = points[i]

            for j in range(i + 1, n):
                x2, y2 = points[j]

                dx = x2 - x1
                dy = y2 - y1

                if dx == 0 and dy == 0:
                    same += 1
                    continue

                if dx == 0:
                    slope = (1, 0)
                elif dy == 0:
                    slope = (0, 1)
                else:
                    a = abs(dx)
                    b = abs(dy)

                    while b:
                        a, b = b, a % b

                    dx //= a
                    dy //= a

                    if dx < 0:
                        dx = -dx
                        dy = -dy

                    slope = (dy, dx)

                mp[slope] = mp.get(slope, 0) + 1

            if mp:
                result = max(result, max(mp.values()) + same)
            else:
                result = max(result, same)

        return result