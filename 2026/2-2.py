
lines = []
with open("2.input", "r", encoding="utf-8") as file:
    lines = file.readlines()
p = lines[0]

def get_furthest(c, p, w):
    d = p.find(c)
    if d != -1:
        return c, p[:d] + p[d+1:]
    else:
        C = ""
        L = -1
        for i in "roygbv":
            d = w.find(i)
            if d != -1 and p.find(i) != -1:
                if d > L or d == 0:
                    L = 6 if d == 0 else d
                    C = i
        return C, p.replace(C, "", 1)

dist = 0
waypoints = "roygbv"
c = "r"
while len(p) > 0:
    c, p = get_furthest(c, p, waypoints + "roygbv")

    skip = 0
    d = waypoints.find(c)
    if d == -1 or d == 0:
        waypoints += "roygbv"
    if d == 0:
        skip = 1
        waypoints = waypoints[1:]

    d = waypoints.find(c)
    waypoints = waypoints[d:]
    dist = dist + skip + d

    
print(dist)