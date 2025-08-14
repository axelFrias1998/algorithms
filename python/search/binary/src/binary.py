class BinarySearch:
    def __init__(self, data):
        self.data = sorted(data)

    def search_recursive(self, target, left=0, right=None):
        if right is None:
            right = len(self.data) - 1
            
        if left > right:
            return -1
        
        mid = (left + right) // 2   
        if self.data[mid] == target:
            return mid
        elif self.data[mid] < target:
            return self.search_recursive(target, mid + 1, right)
        else:
            return self.search_recursive(target, left, mid - 1)
         
    def search(self, target):
        left, right = 0, len(self.data) - 1
        
        while left <= right:
            mid = (left + right) // 2
            
            if self.data[mid] == target:
                return mid
            elif self.data[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
            
        return -1