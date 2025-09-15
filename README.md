For this project I had to utilise Diijsktra's algorithm to find the shortest possible way for a person to pick up a friend on a train.
The person and the friend would have to arrive at the train station at the same time. 
The complexity comes from the roads taking time to travel, meaning that the friend may have already moved on by the time the person arives at the station.
On top of this, distance travelled has to be minimised.

The input given was a graph with nodes for stations and non stations, as well as edges weighted with distance and time.

I solved this problem by noticing that the train drives in a loop (repeating itself as it goes around the track). 
This meant that I could create multiple maps depending on the trains current progress through it's cycle (e.g it takes 5 time units to loop back to the start, so build maps for time=0, time=1 ... time = 4)
I would then connect these maps using each edges time cost (i.e if we are currently on map 0 and there is an edge from node 1 to 2 that takes 3 seconds, go to node 2 in map 3. Modulus was used to ensure we did not exceed the trains cycle time)
This would construct a graph that diijkstra's could be applied to, in order to find a shortest path (if possible) from the person to a pickup location.

A1TrainPickup2004.py runs the algorithm and the other python files are testcases made by me and other students.

See code comments for more details.
