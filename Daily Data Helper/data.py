class Message:
    def __init__(self):
        self.message = ""
    def getinput(self):
        self.message= input("Enter today's Message: ")
    def get_message(self):
        print("Message in uppercase: ",self.message.upper())
Daily_message = Message()
Daily_message.getinput()
Daily_message.get_message()

print()

class Helpersession:
    def __init__(self):
        print("Helper session Started!")
    def __del__(self):
        print("Helper session ended!")
helpersession_obj = Helpersession()

class PairFinder:
    temp=0
    def __init__(self,number,numlist):
        self.number=number
        self.numlist=numlist


    def findingpair(self):
        print("finding pairs")
        temp=self.num
        for i in range(0,len(self.numlist)):
            for j in range(i + 1, len(self.numlist)):
                if self.numlist[i] + self.numlist[j] == self.number:
                    print("Pair:", self.numlist[i], self.numlist[j])
                    print("Positions:", i, j)    
obpairs = PairFinder()
obpairs.number
obpairs.numlist
obpairs.findingpair()        





        