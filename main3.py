class pair_element:
     def twoSum(self,t,value):
          
            lookup={}
            for i,j in enumerate(t):
              if value -j in lookup:
                 print("elements are :")
                 print(value-j,j)
              lookup[j]=i


t=(10,20,30,40,50,60,70)
value=int(input("Enter the value: "))

obj =pair_element()
obj.twoSum(t,value)
