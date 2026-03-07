def is_alternating(s):
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            return False
    return True

def two_characters(s, checker=is_alternating):
    distinct_chars = list(set(s))
    max_len = 0
    
    for i in range(len(distinct_chars)):
        for j in range(i + 1, len(distinct_chars)):
            c1, c2 = distinct_chars[i], distinct_chars[j]
            filtered_s = [char for char in s if char == c1 or char == c2]
            
            if checker(filtered_s):
                max_len = max(max_len, len(filtered_s))
                
    return max_len
