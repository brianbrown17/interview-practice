class Solution:
    def longestPalindrome(self, s: str) -> str:
        sol_matrix = []
        for k in range(len(s)):
            tmp_list = [{"len": 0, "substring": ""} for _ in range(len(s))]
            sol_matrix.append(tmp_list)

        longest_substring = ""
        longest_substring_length = 0
        
        for i in range(len(s)):
            for j in range(len(s)):
                top_char = s[j]
                side_char = s[i]
                if top_char == side_char:
                    if i-1 >= 0 and j+1 < len(s):
                        tmp_obj = sol_matrix[i-1][j+1]
                        sol_matrix[i][j] = {"len": tmp_obj["len"]+1, "substring": tmp_obj["substring"]+top_char}
                    else:
                        sol_matrix[i][j] = {"len": 1, "substring": top_char}
                    
                    if sol_matrix[i][j]["len"] > longest_substring_length:
                        longest_substring = sol_matrix[i][j]["substring"]
                        longest_substring_length = sol_matrix[i][j]["len"]


                    #check if longest
        print(sol_matrix)
        return longest_substring
        
    #     b  a  b  a  d
    # b   1  0  1  0  0
    # a   0  2  0  1  0
    # b   3  0  2  0  0  
    # a   0  3  0  1  0
    # d   0  0  0  0  1

    #     c  b  b  d
    # c   -  0  0  0
    # b   0  -  1  0
    # b   0  1  -  0
    # d   0  0  0  -