class Solution(object):
    def isRectangleCover(self, rectangles):

        area = 0

        minX = float('inf')
        minY = float('inf')
        maxX = float('-inf')
        maxY = float('-inf')

        corners = set()

        for x1, y1, x2, y2 in rectangles:

            minX = min(minX, x1)
            minY = min(minY, y1)
            maxX = max(maxX, x2)
            maxY = max(maxY, y2)

            area += (x2 - x1) * (y2 - y1)

            points = [(x1, y1), (x1, y2),
                      (x2, y1), (x2, y2)]

            for point in points:
                if point in corners:
                    corners.remove(point)
                else:
                    corners.add(point)

        expectedArea = (maxX - minX) * (maxY - minY)

        expectedCorners = {
            (minX, minY),
            (minX, maxY),
            (maxX, minY),
            (maxX, maxY)
        }

        return area == expectedArea and corners == expectedCorners