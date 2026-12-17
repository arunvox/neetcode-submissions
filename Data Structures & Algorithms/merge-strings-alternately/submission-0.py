class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        pt1,pt2 = 0,0
        arr=[]
        k =0
        while (1):
            if pt1<len(word1):
                arr.append(word1[pt1])
                pt1+=1
            if pt2<len(word2):
                arr.append(word2[pt2])
                pt2+=1
            if pt1 == len(word1) and pt2 == len(word2):
                result = "".join(arr)
                return result