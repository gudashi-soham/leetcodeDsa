class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        seen=[]
        while n!=1 and n not in seen:
            seen.append(n)
            result=[]

            while(n>0):
                rem=n%10
                n//=10
                result.append(rem**2)
            if sum(result)==1:
                return True
            else:
                n=sum(result)
        return n==1            


        
        