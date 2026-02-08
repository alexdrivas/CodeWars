def solution(text, ending):

    # check length edge case     
    if len(text) < len(ending):
        return False
    
    # reverse strings
    reverse_text = text[::-1]
    reverse_ending = ending[::-1]
    
    # loop / conditional
    for i in range(len(reverse_ending)):
        if reverse_ending[i] != reverse_text[i]:
            return False           
    return True
