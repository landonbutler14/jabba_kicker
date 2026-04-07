class TimeHourMinute:
    def __init__(self,hour:int,minute:int):
        remainder = minute % 60
        self._minute = remainder
        self._hour = round(remainder/60) + hour 
    def __str__(self):
        return f"{self._hour}:{self._minute}"
    @property
    def hour(self):
        return self._hour
    
    @hour.setter
    def setHour(self, hour):
        self._hour = hour    

    @property
    def minute(self):
        return self._minute 

    @minute.setter
    def setMin(self, minute):
        self._minute = minute

    @property
    def time(self, hour, minute):
        if(minute>=60):
            hour += 1

    def __add__(self,other):
        return TimeHourMinute(self._hour + other, self._minute)



def main():
    t1 = TimeHourMinute(1, 100)
    print(t1)
    t2 = t1 + 3
    print(t2)
    print(t1+t2)
    t1 += t2
    print(t1)

if __name__ == "__main__":
    main()

        
