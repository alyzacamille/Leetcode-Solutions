// Time Complexity: O(n)
// Space Complexity: O(1)
void reverseString(char* s, int sSize) {
    for (int i=0, j=sSize-1; i<j; i++, j--)
    {
        char temp = s[j];
        s[j] = s[i];
        s[i] = temp;
    }
}
