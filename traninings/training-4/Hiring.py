from abc import ABC,abstractmethod

class Candidate(ABC):
    def __init__(self,name,family,idCode,filedOfStudy,address):
        self._name = name
        self._family = family
        self._idCode = idCode
        self._filedOfStudy = filedOfStudy
        self._address = address

    @abstractmethod
    def calcScore():
        pass


class FreeCandidate(Candidate):
    def __init__(self,name, family, idCode, filedOfStudy, address,interviewScore,testScore):
        super().__init__(name, family, idCode, filedOfStudy, address)
        self.__interviewScore = interviewScore
        self.__testScore = testScore

    def calcScore(self):
        if(self.__interviewScore>=0 and self.__interviewScore<=100 and self.__testScore>=0 and self.__testScore<=100):
            finalScore = (self.__interviewScore+self.__testScore)/2
            return finalScore
        else:
            print("interviewScore and testScore must be between 0 and 100")


class EliteCandidate(Candidate):
    def __init__(self,name,family,idCode, filedOfStudy, address,uniRate,avg):
        super().__init__(name, family, idCode, filedOfStudy, address)
        self.__uniRate = uniRate
        self.__avg = avg

    def calcScore(self):
        if(self.__avg>=16):
            finalScore = (EliteCandidate.calcAvgScore(self.__avg)+EliteCandidate.calcRateScore(self.__uniRate))/2
            return finalScore
        else:
            print("avg must be larger than 16")

    @staticmethod
    def calcRateScore(rate):
        if(rate == 1):
            return 100
        elif(rate == 2):
            return 80
        elif(rate == 3):
            return 60
        
    def calcAvgScore(avg):
        if(avg >= 16 and avg <17.5):
            return 60
        elif(avg>=17.5 and avg<18.5):
            return 80
        elif(avg>=18.5):
            return 100

class EmployeeCandidate(Candidate):
    def __init__(self,name,family,idCode, filedOfStudy,address,avgPerformance,workExperience):
        super().__init__(name, family, idCode, filedOfStudy, address)
        self.__avgPerformance = avgPerformance
        self.__workExperience = workExperience

    def calcScore(self):
        if(self.__avgPerformance>=0 and self.__avgPerformance<=100 and self.__workExperience>=1):
            finalScore = (EmployeeCandidate.calcWorkExperienceScore(self.__workExperience)*self.__avgPerformance)+self.__avgPerformance
            return finalScore
        else:
            print("interviewScore and testScore must be between 0 and 100 and workExperience must be larger than 1")

    @staticmethod
    def calcWorkExperienceScore(exp):
        if(exp>=1 and exp<5):
            return .1
        elif(exp>=5):
            return .2

freeCan = FreeCandidate("Abolfazl","boorboory",4980455679,"Computer","Tehran",90,100)
eliteCan = EliteCandidate("Reza","ahmadi",4587485279,"Computer","mashhad",2,18)
employeeCan = EmployeeCandidate("Neda","Ghanbari",4284453649,"Computer","esfahan",70,3)

candidates = []
candidates.append(freeCan)
candidates.append(eliteCan)
candidates.append(employeeCan)

for can in candidates:
    if(can.calcScore()>=90):
        print(f"{can._name} passed")
    else:
        print(f"{can._name} failed")