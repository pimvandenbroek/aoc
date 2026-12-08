import os
from helpers import tsprint, ttime
from collections import Counter

data = open(0).read().rstrip()
waypoints = "roygbv"

### Solution for part one
def part_one():
  answer = 0
  current = waypoints[0]
  for waypoint in data:
    i_src = waypoints.find(current)
    i_dest = waypoints.find(waypoint)
    dist = i_dest - i_src
    if dist <= 0:
        answer += (len(waypoints) - abs(dist))
    else:
        answer += dist
    current = waypoint
  tsprint(f"First answer: {str(answer)}")
  return ttime()


### Solution for part two
def part_two():
  answer = 0
  new = "".join(sorted(data))
  c = Counter(new)
  instructions = ""
  for point in "rvbgyo":
      instructions += point * c[point]
  current = instructions[0]
  for waypoint in instructions:
      i_src = waypoints.find(current)
      i_dest = waypoints.find(waypoint)
      dist = i_dest - i_src
      if dist <= 0:
          answer += (len(waypoints) - abs(dist))
      else:
          answer += dist
      current = waypoint
  tsprint(f"Second answer: {str(answer)}")
  return ttime()


### Running the solutions
tsprint(f"Starting {os.path.basename(os.getcwd())}")
part_one_time = part_one()
part_two_time = part_two()
tsprint(
  f"Part two took {round(part_two_time / part_one_time, 2)} times longer than part one"
)
tsprint(f"Finished {os.path.basename(os.getcwd())}")
