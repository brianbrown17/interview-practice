


def rotate_matrix(matrix):
    if len(matrix) == 0:
        return [[]]
    if len(matrix) != len(matrix[0]):
        return None
    
    for i in range(len(matrix) // 2):
        max_len = len(matrix[i])
        top = [matrix[i][k] for k in range(i,max_len-i)] 
        left = [matrix[max_len-k-1][i] for k in range(i,max_len-i)] 
        bottom = [matrix[max_len-i-1][max_len-k-1] for k in range(i,max_len-i)] 
        right = [matrix[k][max_len-i-1] for k in range(i,max_len-i)] 

        tmp_ind = 0
        for k in range(i,max_len-i):
            matrix[i][k] = left[tmp_ind]
            matrix[max_len-k-1][i] = bottom[tmp_ind]
            matrix[max_len-i-1][max_len-k-1] = right[tmp_ind]
            matrix[k][max_len-i-1] = top[tmp_ind]
            tmp_ind += 1
    return matrix
 

if __name__ == '__main__':
    matrix = [[1,5,7],[9,6,3],[2,1,3]]
    rotated = rotate_matrix(matrix)
    should_rotated = [[2, 9, 1], [1, 6, 5], [3, 3, 7]]
    print("result", rotated)
    if rotated == should_rotated:
        print("SUCCESS")
    else:
        print("FAIL")

