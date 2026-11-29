func subarraySum(nums []int, k int) int {
	
	if len(nums) == 0 {
		return 0
	}

	prefix := make(map[int]int)
	prefix[0] = 1
	n := len(nums)
	curr := 0
	res := 0

	for i := 0; i < n; i++ {
		curr += nums[i]
		if val, exists := prefix[curr - k]; exists {
			res += val
		}
		prefix[curr] += 1
	}

	return res
}

/*
- Time complexity: O(n), where n = len(nums).
- Space complexity: O(n).
*/