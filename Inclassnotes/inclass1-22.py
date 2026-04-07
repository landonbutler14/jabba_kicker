class Employee:
    _employeeCount:int = 0
    def __init__(self,name:str ="",salary:float = 0.0) ->None:
        self._name = name
        self._salary = salary
        Employee._employeeCount +=1
    
    @property
    def salary(self)->float:
        return self.salary
    
    
    def _get_name(self) ->str:
        return self.name
    
    def _set_name(self, value) ->None:
        self.name = value

    def _get_salary(self)->float:
        return self.salary
    
    def _set_salary(self,value)->None:
        self.salary = value

    def displayEmployee(self)->str:
        return f"Name: {self.name}, Salary: {self.salary}"
    def displayCount(self)->None:
        print(f"Total Employees: {Employee._employeeCount}")
    
    
def main():
    pass


if __name__ == "__main__":
    main()