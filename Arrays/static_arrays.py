

# Reading from an array 
def read_array(arr, i):
    return arr[i]


# Transversing through an array
def transverse_arr(arr):
    for i in range(len(arr)):
        print(arr[i])
    return arr


#deleting from the end of an array
def remove_end(arr):
    if len(arr) > 0:
        arr[len(arr) - 1] = 0
    return arr


# deleting at the ith index
def del_ith_index(arr, index):
    for i in range(index + 1, len(arr)):
        arr[i - 1] = arr[i]
    arr[len(arr) - 1] = 0
    return arr



#Inserting in the middle
def insertMiddle(arr, i, n, length):
    for index in range(length - 1 , i - 1, -1):
        arr[index + 1] = arr[index]
    arr[i] = n
    return arr

next = [2, 4, 6, 8, 10, 0]

print(insertMiddle(next, 1, 3, 5))
