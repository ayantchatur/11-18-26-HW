class Node:
    def __init__(self, data):
        self.data = data
        self.leftNode=None
        self.rightNode=None

def sum(t):
    if t==None:
        return(0)
    
    return sum(t.leftNode) + t.data + sum(t.rightNode)

treesRoot=Node(2189494812934)
root=treesRoot
for i in range(1,67):
    root.leftNode=Node(1)
    root=root.leftNode
    root.rightNode=Node(1928349238192123412312321313132)

print(sum(treesRoot))