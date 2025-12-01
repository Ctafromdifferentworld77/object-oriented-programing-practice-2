class ListSearch:
    def __init__(self,items):
        self.items=items
    def find_index(self,target):
        for index,value in enumerate(self.items):
            if value==target:
                return index
        return -1 #not found
data=ListSearch(['Ginger','percian','British short hair'])
print(data.find_index('Ginger'))
