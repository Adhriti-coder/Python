#Write a Python program to create a class that will find the numbers in the tuple that add up to a sum #and return the position of elements. The value of the sum can be taken as input from the user. Tuple #- (10,20,30,40,50,60,70)
class Pair_of_elements:
    temp=0
    def __init__(self,num,nlist):
        self.num=num
        self.nlist=nlist


    def findingpair(self):
        print("finding pairs")
        temp=self.num
        for i in range(0,len(self.nlist)):
            for j in range(i + 1, len(self.nlist)):
                if self.nlist[i] + self.nlist[j] == self.num:
                    print("Pair:", self.nlist[i], self.nlist[j])
                    print("Positions:", i, j)
            
            

        
        
print("This is the list - [10,20,30,40,50,60,70]")
num=int(input("Enter the number whose pair you want to find ? "))
numlist = [10,20,30,40,50,60,70]
ob=Pair_of_elements(num,numlist)
ob.findingpair()
