def funny_string(s):
    r = s[::-1]
    n = len(s)
    
    diff_s = []
    diff_r = []
    
    for i in range(1, n):
        diff_s.append(abs(ord(s[i]) - ord(s[i-1])))
        diff_r.append(abs(ord(r[i]) - ord(r[i-1])))
    
    if diff_s == diff_r:
        return "Funny"
    else:
        return "Not Funny"
