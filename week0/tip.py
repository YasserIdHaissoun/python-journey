def dollars_to_float(d):
    d = d.replace("$", "")
    return(float(d))

def percent_to_float(p):
    p = p.replace("%", "")
    p = float(p)
    return(p/100)

#print(dollars_to_float("$50.00"))
#print(percent_to_float("15%"))