
lines = []
with open("2.input", "r", encoding="utf-8") as file:
    lines = file.readlines()
p = lines[0]
dist = 0
waypoints = "roygbv"
while len(p) > 0:
    c = p[0]
    p = p[1:]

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