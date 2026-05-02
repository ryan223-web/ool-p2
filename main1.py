class Employee:
    def __init__(self):
      print('Employee created')



    def __del__(self):
        print('Destructor called, Employee deleted.')





def create_obj():
        print('Creating Object')
        obj = Employee()
        del obj
           

create_obj()