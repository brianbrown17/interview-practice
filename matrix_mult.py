def dot_product(m1,m2):
    new_arr = []
    for i in range(len(m1)): 
        sum = 0
        for j in range(len(m1[i])):
            sum += m1[i][j] * m2[j][i]
        new_arr.append(sum)
    return new_arr

if __name__ == "__main__":
    m1 = [
        [1,2,3],
        [1,2,3]
    ]
    m2 = [
        [4,4],
        [5,5],
        [6,6]
    ]
    print(dot_product(m1, m2))
