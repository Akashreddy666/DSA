class Solution(object):
    def hIndex(self, citations):
        """
        :type citations: List[int]
        :rtype: int
        """
        n = len(citations)
        h = 0
        citations.sort(reverse = True)
        while h<n and citations[h] > h:
            h += 1
        return h



        


      