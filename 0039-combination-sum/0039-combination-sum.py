class Solution(object):
    def combinationSum(self, candidates, target):

        result = []

        def solve(index, arr, total):

            if total == target:
                result.append(arr[:])
                return

            if index >= len(candidates) or total > target:
                return

            # Take the current element
            arr.append(candidates[index])
            solve(index, arr, total + candidates[index])

            arr.pop()

            # Skip the current element
            solve(index + 1, arr, total)

        solve(0, [], 0)

        return result