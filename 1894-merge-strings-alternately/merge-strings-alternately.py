class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        list1 = list(word1)
        list2 = list(word2)
        ans=""
        l=0
        m=0
        while l<len(list1) and m<len(list2):
            ans+=list1[l]
            ans+=list2[m]
            l+=1
            m+=1
        while l<len(list1):
            if l<len(list1):
                ans+=list1[l]
                l+=1
        while m<len(list2):
            if m<len(list2):
                ans += list2[m]
                m+=1
        return ans
