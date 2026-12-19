class Solution:

    def encode(self, strs: List[str]) -> str:
        final=""
        for i in strs:
            temp=str(len(i))+"*"+i
            final+=temp
        print(final)
        return final

    def decode(self, s: str) -> List[str]:
        print(s)
        print(len(s))
        final=[]
        
        i=0
        # j=None
        while i<len(s):
            print("i:",i)
            if s[i].isdigit():
                length=""
                for j in range(i,len(s)):
                    print("j:",j,"s[j]:",s[j])
                    if s[j].isdigit():
                        length+=s[j]
                    else:
                        break
                print("length:", length)
                if s[i+len(length)]=="*":
                    start=i+len(length)+1
                    end=start+int(length)
            
                    print(start,end)
                    stri=s[start:end]
                    print(stri)
                    final.append(stri)
                    i=end
                else:
                    i+=1
            else:
                i+=1
        print(final)
        return final


                
