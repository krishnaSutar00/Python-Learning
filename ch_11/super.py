class TopClass:
  
    def  __init__(self):
        print("The constructor of top class")



class second(TopClass):
    
    def  __init__(self):
        super().__init__()
        print("The constructor of Second class")

  


class Third(second):
    
    def  __init__(self):
        
        super().__init__()
        print("The constructor of third class")
 


p=Third()

    