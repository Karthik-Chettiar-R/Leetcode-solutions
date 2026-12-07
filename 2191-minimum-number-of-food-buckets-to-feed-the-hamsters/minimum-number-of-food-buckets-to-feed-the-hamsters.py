class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        
        leftPossible=False
        bucketPlaced=False
        buckets=0

        for i in range(len(hamsters)):
            #if i==len(hamsters)-3:
           #     return [leftPossible,bucketPlaced]
            if hamsters[i]=='H':
                if bucketPlaced:
                    bucketPlaced=False
                    leftPossible=False
                    continue
                else:
                    if i+1<len(hamsters) and hamsters[i+1]=='.':

                        bucketPlaced=True
                        leftPossible=False
                        buckets+=1

                    elif leftPossible:
                        buckets+=1
                        leftPossible=False
                        bucketPlaced=False
                    
                    else :
                        return -1

            elif hamsters[i]=='.':
                if i+1<len(hamsters) and hamsters[i+1]=='H':


                    leftPossible=True
                else:
                    bucketPlaced=False

        return buckets

       # leftPossible T
       # bucketPlaced F


                
        # b h . . h b h

        # b h 

        # h b h

        # h b b h

 