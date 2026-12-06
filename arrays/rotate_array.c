// Time Complexity: O(n)
// Space Complexity: O(n)
// In the future, I plan to revisit this problem to figure out how to optimize my solution for O(1) space complexity

void rotate(int* nums, int numsSize, int k) {
    int* newNums = malloc(numsSize * sizeof(int));
    if (newNums == NULL) return;
    k %= numsSize;
    for (int i = (numsSize - k) % numsSize, j = 0; j < numsSize; i = (i + 1) % numsSize, j++)
        newNums[j] = nums[i];
    memcpy(nums, newNums, numsSize * sizeof(int));
    free(newNums);
}
