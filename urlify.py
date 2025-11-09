def urlify(in_string):
    found_char = False
    new_ind = len(in_string) - 1
    l_ind = len(in_string) - 1
    while l_ind >= 0:
        curr_char = in_string[l_ind]
        if curr_char == ' ':
            if found_char:
                in_string[new_ind] = '0'
                in_string[new_ind-1] = '2'
                in_string[new_ind-2] = '%'
                new_ind -= 3
        else:
            found_char = True
            in_string[new_ind] = curr_char
            new_ind -= 1

        l_ind -= 1
    return in_string