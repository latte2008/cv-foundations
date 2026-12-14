def dot(u, v):
    if len(u)!= len(v):
        raise ValueError("Non-parallel vectors")
    total=0
    for x,y in zip(u, v):
        total+=x*y
    return total
def norm(u):
    sum = 0
    for x in u:
        sum+=x**2
    return sum**0.5
img = [
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9, 10, 11, 12],
    [13, 14, 15, 16],
]
def crop(mat, r, c, h, w):
    sub =[]
    for row in mat[r:r+h]:
        sub.append(row[c:c+w])
    return sub
def matmul(A,B):
    if len(A[0])!=len(B):
        raise ValueError("Error")
    s = []
    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            u = [y[j] for y in B]
            row.append(dot(A[i],u))
        s.append(row)
    return s
if __name__ == "__main__":
    assert dot([3, 4], [1, 2]) == 11
    assert norm([3, 4]) == 5.0
    assert crop(img, 1, 1, 2, 2) == [[6, 7], [10, 11]]
    assert matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]
    assert matmul([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]) == [[58, 64], [139, 154]]
    print("All tests passed!")