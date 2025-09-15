import heapq
import math


"""
Note: for my complexity analysis, Time it takes to complete one train revolution will
not be considered since it does not approach infinity or a particular value. 

It has a maximum of 95 since there are 20 total stations and a maximum of 5 minutes between them.

"""



def create_graph_from_list(roadList : list[tuple]):
    """
	Function description: This function takes a list of roads and puts it into graph format.

	Approach description: For each road in the roads list, take the first value as the index and put the others into a tuple in the list at that index.

	Input: 
		roadList: A list containing roads, each road is a tuple as follows (LocationStart: int, LocationEnd: int, cost: int, speed: int)
		
	Output: Modified Adjacency List

    node ID  |  (edges : (nextNode, cost, speed), -1)
    0        |  [[(1,15,4), (2,20,3)]) , -1]
    

    Each node stores a tuple, first value is a list of edges, second is -1, indicating that it is not a station. This will be used later.
		
		Time complexity: O(R+L),  where R is the number of roads in the input list.
                                  L is the number of locations that the roads can lead to

		Time complexity analysis: 

            O(R+L)
		
			The function iterates through every road. O(R)
            Whenever it sees that the current road id is bigger than the length of the adjancy list, it makes up the difference.
            This causes the function to create a new list for every location a road can get to. This only happens once per new location and is therefore O(L).
            
			
		Auxilary Space complexity: O(R+L)

        Space complexity: O(R+L)

		Space complexity analysis: 

            aux: O(R+L)

        The function creates an adjacency array structure, creating a list of every location O(L) and within that list,
        it adds a list containg a list and an integer O(1). Within the inner list, it adds every road as an edge O(R)

            total: O(R + L)
        
        The initial list only contains a list of roads O(R) which is already covered
	"""
    
    
    adjacencyList = []

    #Create Empty Adjacency List
    for road in roadList:
        if road[0]+1 > len(adjacencyList):
            for i in range(len(adjacencyList),road[0]+1):
                adjacencyList.append([[],-1])
        
        adjacencyList[road[0]][0].append((road[1],road[2],road[3]))
 
    
    return adjacencyList


def set_stations_and_get_max_time(BasicGraph : list, stations: list, friendStart):
    """
	Function description: Edit's the adjacency list to set the stations arrival time to its relative time within a single train loop and
    returns the time it takes to complete a train loop.

	Approach description: Firstly, we find the index of the friends starting station within the list of trains. 
    After this, starting at this index, we iterate through every other station. Starting at 0, a record of the total time (t) that 
    has passed to arrive at this station is kept, and swapped with the -1 in the graphs. Later, if the program detects this number as 
    -1, it will recognise it as a non station. Otherwise, it will recognise it a station that is arrived at when time since first station is t.
    The function also returns the last t value which is the total time it takes to complete a revolution (T).

	Input: 
        BasicGraph : our modified adjacency list returned in create_graph_from_list(). We modify its station value
        stations : A list of tuples containg the stations of the road map. The tuple is as follows (Station Node: int, Time to next station: int)
        friendStart : an integer containg the node of the station at which the friend starts
			
    Output: 

		Time complexity: O(S), where S is number of stations in the graph
		Time complexity analysis : 

        O(2S) -> O(S)

        The function iterates through station to find the station the friend is at O(S). It then iterates through stations again
        to calculate the times between each station O(S)
			
		Auxilary Space complexity: O(1)
        Space Complexity: O(R + L) R is number of roads
                                   L is number of locations

		Space complexity analysis: 

            aux: O(1)

        The function modifies existing space, and only returns a single integer O(1)

            total: the inputs are a list of stations O(S), the basic graph O(R + L) and the friends starting location O(1)
            S is a subset of L.

	"""
    
    stationCount = 0

    arrivalTimeByModMaxStations = 0

    
    #In the stations list, gets the index of the starting station 
    #O(S)
    currentIndex = None
    for i,station in enumerate(stations):
        if station[0] == friendStart:
            currentIndex = i

    assert currentIndex != None, "Friend does not start at a station"
    #print(currentIndex)

    

    #iterates through every stataion, starting at the friendStart station
    while stationCount < len(stations):

        #Add Station
        stationIndexInGraph = stations[currentIndex][0]

        BasicGraph[stationIndexInGraph][1] = arrivalTimeByModMaxStations

        #Modify time
        arrivalTimeByModMaxStations += stations[currentIndex][1]

        #next index 
        currentIndex = (currentIndex + 1) % len(stations)
        stationCount += 1
    
    #print(arrivalTimeByModMaxStations)
    return arrivalTimeByModMaxStations

def get_neighbours(basicGraph, nodeIndex):
    """
	Function description: Returns neighbouring nodes of a node in a graph

	Approach description: Within the modify adjacency list, we return the list of edges from the input node

	Input:
        basicGraph: our modified adjacency list returned in create_graph_from_list()
        nodeIndex: an integer containing the current node
       
			
    Output: 
        A list of the nodes neighbours containg tuples of (neighbour node ID, cost, speed)

		Time complexity: O(1)
		Time complexity analysis : 

        O(1)

        The function does 1 calculation, it returns an existing list.

  
			
		Auxilary Space complexity: O(1)
        Space Complexity: O(R+L)

		Space complexity analysis: 

            aux: O(1)

            The function returns an existing list O(1).

            total: 
             
            The function takes the basic graph as an input O(R+L)


	"""
    return basicGraph[nodeIndex][0]

def check_if_station(basicGraph, nodeIndex):
    """
    Function description: Returns the nodes station time number.

	Approach description: a function designed to make code more readable

	Input:
        basicGraph: our modified adjacency list returned in create_graph_from_list()
        nodeIndex: an integer containing the current node 
			
    Output: 
        The time (integer) within the train loop the station is arrived at
        OR -1 if the node is not a station 

		Time complexity: O(1)
		Time complexity analysis : O(1)
			
		Aux Space complexity: O(1)
        Space Complexity: 
		Space complexity analysis: 

        

        
    """
    return basicGraph[nodeIndex][1]

def initialise_state_graph(basicGraph, maxTime):
    """
    Function description: Creates an empty graph that depends on the nodes from the original graph

	Approach description: Builds a state graph with maxTime * the amount of nodes in the original graph.
    When you do floor division on a node on this graph by maxTime you get the node of the original graph.

	Input:
        basicGraph: our modified adjacency list returned in create_graph_from_list()
        maxTime: The time it takes to complete one train cycle. Each node in the basic graph has one node per maxTime in the 
        state graph.
     
			
    Output:
        An empty adjacency list for the state graph

		Time complexity: O(L) Where L is number of locations in the graph
		Time complexity analysis : 
        
        O(L)

        There are maxTime (T) calculations for each node in the original graph. This means there are T calculation for 
        every road (L) O(L*T). However, T does not approach infinity or a particular value since it's maximum value is 95 and is therefore
        not considered in complexity calculations O(L). 
			
		Aux Space complexity: O(L)
        Space Complexity: O(R+L)

		Space complexity analysis: 

        aux: 

        The function creates a list, in that list an empty list is created for each location O(L)

        total: 

        The function takes the basic graph as an input O(R+L)
    """
    adjacencyList = []

    #Create empty state graph based on basic graph
    for node in basicGraph:
        for i in range(maxTime):
            adjacencyList.append([])
    
    return adjacencyList

def from_basic_get_state_node(basicNodeIndex, maxTime, offset):    
    """
    Function description: Gets the required state node of a node in the basic graph. 

	Approach description: Multiplies the current node by maxTime and applies the offset based on the state the node is in
    e.g ( maxTime = 2, basicNode = 1, if offset is 0, train is at start, if offset is 1, train is one time unit into the train loop)

	Input:
        basicNodeIndex: a node of the basic graph
        maxTime: The time it takes to complete one train cycle.
        offSet: each node has maxTime values in the state graph. This variable is the way to access these values
        by applying an offset to basicnode*maxTime.
     
			
    Output:
        An integer, the required node of the state graph

		Time complexity: O(1)
		Time complexity analysis : O(1)
			
		Aux Space complexity: O(1)
        Space Complexity: O(1)

		Space complexity analysis: 

        The function only preforms integer calculations and only requires and returns a constant amount of integers.
    """
    
    assert offset < maxTime, "Offset should not be bigger than maxTime"
    
    return basicNodeIndex*maxTime + offset

def from_state_get_basic_node(stateNodeIndex, maxTime):
    """
    Function description: Gets the corresponding basic node of a node in the state graph.

	Approach description: Uses floor division; when used on a node on the state graph it will return the node of the basic graph.

	Input:
        stateNodeIndex: a node of the state graph
        maxTime: The time it takes to complete one train cycle.
        
     
			
    Output:
        An integer, the required node of the basic graph

		Time complexity: O(1)
		Time complexity analysis : O(1)
			
		Aux Space complexity: O(1)
        Space Complexity: O(1)
		Space complexity analysis: 

        The function only preforms integer calculations and only requires and returns a constant amount of integers.
    """
    return stateNodeIndex // maxTime


def create_state_graph(basicGraph,stateGraph, maxTime, startLocation):
    """
	Function description: Creates the required stategraph with its required edges 

	Approach description: Calls a modified depth first search. This will be explained in the MDFS function.

	Input: 

    basicGraph: an adjacency list containing our original graph
    stateGraph: an adjacency list containing the graph we will create
    maxTime: the time it takes for one train cycle to be completed
    startLocation: The starting location in the basic graph
        
       
			
    Output:
        A list of valid endpoints 

    
		Time complexity: O(R + L) R, number of roads
                                  L, number of locations
		Time complexity analysis:

        See MDFS complexity analysis. 
  
			
		Auxilary Space complexity: O(R + L) L, number of locations
        Space Complexity: O(R + L) 

		Space complexity analysis: 

            aux: See MDFS() O(R), also functions retuns a list of valid stations which is a subset of locations. O(L)


            total: takes the original and state graphs as inputs O(R+L)

       
    """
    stateGraphVisited = [False]*len(stateGraph)
    startLocation = from_basic_get_state_node(startLocation,maxTime,0)
    validEndpoints = []
    MDFS(startLocation,maxTime,stateGraph,basicGraph,stateGraphVisited, validEndpoints)
    
    #print(stateGraph)
    return validEndpoints

def MDFS(currentStateNode,maxTime,stateGraph,basicGraph, visited, validEndpoints):
    """
	Function description: Node by Node, this function creates the state graph and checks if each node is a valid, reachable endpoint.

	Approach description: 

    For a given node of the state graph
    - Get the corresponding basic node
    - Get the train time of the node within the train loop (i.e for max train time 3, it could be 0 1 or 2) (uses modulus of max train time)
    - Check if the node is a station, if the arrival time of the station is equal to the current train time, add it to a list
    - This node is guaranteed to be reachable from the starting node

    For every edge of the given BASIC node (repeated for each node)
    - add the edges time value to the current train time (modulus by maximum train time) to get the next train time
    - use the basic node and the current train time to get the next STATE node
    - add the edge of the basic node to the state node with an updated next node to fit the state node.
    - if the next node is not visited REPEAT this process for the next node 



	Input:
        currentStateNode: Parameter for current node being added to
        maxTime: the amount of time it takes for the train to complete a full loop
        stateGraph: The state graph in adjacency list form. Edges are being created for this graph
        basicGraph: The basic graph in adjacency list form
        visited: a listed of visited nodes
        validEndpoints: a list of nodes that are valid endpoints
        
       
			
    Output: 
        None

    
		Time complexity: O(R + L) R, number of roads in the graph
                                  L, number of locations in the graph
		Time complexity analysis:

        O(R + L)

        The function is a DFS. For every node (location) O(L) it preforms some operations and for every edge it preforms edge (road) adding opertions O(R)
  
			
		Auxilary Space complexity: O(R)
        Space Complexity: O(R+L)

		Space complexity analysis: 

            O(R)
            aux: The graph already exists, so this function only adds edges (roads), The visited list is not created in this function, only modified.

            total: takes the original and state graphs as inputs O(R+L)

       
    """
    visited[currentStateNode] = True
    
    #Get corresponding basic node and current time
    currentBasicNode = from_state_get_basic_node(currentStateNode,maxTime)
    currentTrainTime = currentStateNode % maxTime

    #check if node is a desired end point
    if check_if_station(basicGraph,currentBasicNode) == currentTrainTime:
        validEndpoints.append(currentStateNode)
    

    for neighbour in get_neighbours(basicGraph,currentBasicNode):
        #Get next nodes data
        nextTrainTime = (currentTrainTime + neighbour[2]) % maxTime
        nextStateNode = from_basic_get_state_node(neighbour[0],maxTime,nextTrainTime)

        #add the correct edge to the state graph
        stateGraph[currentStateNode].append((nextStateNode,neighbour[1],neighbour[2]))

        if visited[nextStateNode] == False:
            #visit next node
            MDFS(nextStateNode,maxTime,stateGraph,basicGraph,visited,validEndpoints)
       
            
    

            




def diijsktra(graph,start,maxTime): 
    """
	Function description: Diijsktra's algorithm to find the shortest (cost) path to any given node from a node.

	Approach description: A version of diijsktras algorithm that also returns the time cost to get to the node

	Input:
        graph: Any adjacency list, each edge has (next node, cost, time), i.e it is a directed weight graph.
        start: an integer representing the node of the graph to get the distances for
        
       
			
    Output: 

    
		Time complexity: O(RLog(L)) R is number of roads
                                    L is number of locations
		Time complexity analysis : 

            O(R*Log(L) + L*Log(L)) -> O(R*log(L))

            For road, we need to update the priority queue.
            - Since I used a verision of diijsktras that instead of updating
            the value in the queue, it adds a value into the queue and makes the old
            value out of date. doing this is Log(R) complexity for each node
            - however, since this is a simple graph O(log(|R|)) = O(log (L^2)) = O(2Log(L)) = O(Log(L))
            - Therefore there is a O(R*Log(L)) complexity

            For each location, we need to extract the minimum
            - This occurs when we push something into a heap
            - heap push is Log(L) complexity
            - Therefore there is an O(L*Log(L)) complexity

            O(R*Log(L)) dominates O(L*Log(L)) a R >= L in all cases

  
			
		Auxilary Space complexity: O(L + R)
        Space Complexity: O(R+L)

		Space complexity analysis: 

            aux: 

            The function uses a heap which stores every edge (road) O(R)
            The function also outputs three lists with the number of verticies in each list O(L)

            total: 
            Takes a graph of the input, which is a graph of roads and locations O(R+L)

       
    """
    distances = [math.inf]*len(graph)
    predecessor = [0]*len(graph)
    
    start = from_basic_get_state_node(start, maxTime, 0) #makes sure the start is in the right spot lmfao
    
    distances[start] = 0
    predecessor[start] = start
    
    times = [0]*len(graph)

    heapQueue = []
    heapQueue.append((0,start,0,0))

    #print(distances)
    #print(predecessor)
    #print(heapQueue)

    while heapQueue:
        currentNode = heapq.heappop(heapQueue)
        if distances[currentNode[1]]== currentNode[2]: #key is updated with distance, if an invalid key is found skip
            for neighbour in graph[currentNode[1]]:
                #neighbour represents an edge
                #print(neighbour)
                #print(currentNode)

                #update details if path of less distance is found
                if distances[neighbour[0]] > distances[currentNode[1]]+neighbour[1]:
                    distances[neighbour[0]] = distances[currentNode[1]]+neighbour[1]
                    predecessor[neighbour[0]]=currentNode[1]

                    times[neighbour[0]]= times[currentNode[1]] + neighbour[2]
                
                    heapq.heappush(heapQueue,(distances[neighbour[0]],neighbour[0],distances[neighbour[0]],times[neighbour[0]]))

        
        
        #print(distances)
        #print(predecessor)
        #print(heapQueue)

    return distances,predecessor,times

    

def find_best_paths_begining(validPaths, distances, times):
    """
	Function description: Of all the valid paths, chooses the ones with the smallest cost and if more than one, smallest time

	Approach description: Find the distances and speeds of the valid paths (given by diijkstras algorithm). From the distance/speed lists
    A distances of valid/speeds of valid list is created the index of the each distance/speed in that graph correspond to the value at 
    the same index of the validPaths list i.e (validPaths : [2,5] dist [3, 4], dist of 2 is 3, dist of 5 is 4)

    The function then finds the minimum value in the list and then creates a new list, in this list, the nodes of paths with the 
    minimum distance is stored (i.e a smaller version of the valid paths list)

    This process is then repeated for speed with this smaller valid paths list, if the amount of valid paths is not 1 

	Input:
        validPaths: A list of nodes of the state graph that are valid paths
        distances: A list of distances for every node in the state graph (from start to reach that point)
        times: A list of times for every node in the state graph (from start to reach that point)
        
       
			
    Output: 
        The best possible starting node. It is the end of a path that is both valid and is of minimum time/cost.

    
		Time complexity: O(L) L is the number of locations
		Time complexity analysis: 

        The function iterates through valid paths multiple times, which is a subset of all possible locations O(L)
  
			
		Auxilary Space complexity: O(L)
        Space Complexity: O(L)

		Space complexity analysis: 

            aux: 
            O(L) 

            The function creates multiple lists, which are all subsets of the valids path list which is a subset of all locataions.

            total: O(L)

            Takes valid paths list, valids paths are a subset of locations O(L)
            The other lists encompass all locations O(L)

       
    """
    if not validPaths:
        return []
    
    #Each index of each list is mapped to a node in valid path

    #find distances/sped of valid
    distancesOfValid = []
    speedsOfValid = []
    for node in validPaths: #O(V)
        distancesOfValid.append(distances[node])
        speedsOfValid.append(times[node])

    #print(validPaths)
    #print(distancesOfValid)
    #print(speedsOfValid)

    #get smallest distance
    smallestValue = min(distancesOfValid)

    #Of the valid paths, gets the index's of the ones with the smallest distance
    smallestCostPathsIndex = [] #O(V)
    for i,distance in enumerate(distancesOfValid):
        if distance == smallestValue:
            smallestCostPathsIndex.append(i)

    #print(smallestCostPathsIndex)

    #Early break
    if len(smallestCostPathsIndex) == 1:
        return validPaths[smallestCostPathsIndex[0]]

    #Of the remaining paths, find their speed
    speedsOfSmallestCost = [] #O(S)
    for i in smallestCostPathsIndex:
        speedsOfSmallestCost.append(speedsOfValid[i])

    #print(speedsOfSmallestCost)

    #Eliminate all except the smallest values
    smallestValue = min(speedsOfSmallestCost)
    fastestPathsIndex = [] #O(S)
    for i,speed in enumerate(speedsOfSmallestCost):
        if speed == smallestValue:
            fastestPathsIndex.append(i)
    
    return validPaths[fastestPathsIndex[0]]

def find_final_path(predecessor, bestNode,maxTime):
    """
	Function description: Takes a node and develops a shortest path from that node to the starting location.

	Approach description: Adds a node (converted from state to basic), looks at the next node at the first nodes index in the predcessor array, 
    Then adds that node and repeats. It stops once it finds a node whos predessecor is itself


	Input:

    predecessor: a list of nodes predessors in their shortest path to a source node
    bestNode: the minimum cost/time valid node
    maxTime: time it takes for one train loop
        
       
			
    Output: 

    The optimal path that reaches the friend from the starting location

    
		Time complexity: O(L) L, number of locations
		Time complexity analysis : 

        Iterates through the best path, which is a subset of every location in the state graph. O(L)
        There is always a finite number of nodes in the best path, since we are finding a shortest path
        of the state graph and the state graph has no negative cycles. Also reverses this list O(L).
  
			
		Auxilary Space complexity: O(L)
        Space Complexity: O(R+L)

		Space complexity analysis: 

            aux: 
                Creates a list containing the nodes of the best path O(L)

            total: 
                takes an array of predecessors of all nodes (locations) in the graph O(L)
       
    """
    
    #Add node, find predecessor, repeat for predecessor.
    currentNode = bestNode
    finalPath = []
    while True:
        
        finalPath.append(from_state_get_basic_node(currentNode,maxTime))
        nextNode = predecessor[currentNode]
        if currentNode == nextNode:
            break
        currentNode = nextNode
    
    finalPath.reverse()

    return finalPath

        


        
def intercept(roads, stations, start, friendStart):
    """
	Function description: Finds the best possible path so that someone may intercept their dickhead friend who refuses
    to get off the train unless they are there.

	Approach description: 

    - Creates a basic graph from input
    - From that graph, creates a state graph containing every position one can be in at every time of the train cycle 
    - Runs diijsktras algorithm of said graph
    - Calculate which path is best 
    - Return the best path, as well as its weight and time cost

    
    Main Idea:
    
    The idea I had for this assigment was to develop a form of state graph from the given input.
    This state graph would contain a node for every node in the original graph multiplied by the time
    it takes for one full loop. This is because each node can be in that many states. For example,
    if the time of a full train loop is 3, then every node has 3 possible states. For example, for the node A, 
    A could be (A, 0) (train at starting position), (A,1) (train left station) or (A,2) (train is about to arrive at beginning).
    This time is a looping in a circular pattern like a clock, i.e modulus by the total train time.

    I will use the time weight in the original graph to create the edges between these nodes, for example, if it takes 2 second to get from A to B
    (A,0) would connect to (B,2). Doing this allows me to create a finite graph where every possibility is mapped out, and diijsktras can be 
    ran on this graph to achieve a shortest path to any possibility using the cost weight on the edges of the path.
    
    I also created a way to detect when arriving at one of these nodes would be equivelent to arriving at a station when the friend 
    is there. For each station, I would store the time within the train cycle that the train arrives there (i.e 1 -2-> 2 -1-> 1 , train arrives at station 2 
    at 2 units of ime within in the train cycle), when creating the state graph, I would create an external list of valid endpoints i.e when the stations nodes arrival time
    is equal to the time on one of the stations state nodes (i.e A is a station and Station Time is 1. For (A,0),(A,1),(A,2): (A,1) is a valid endpoint)

    I can then choose the best path from the valid endpoints (lowest cost found by diijktras) and use backtracking with diijsktras predecessor array to find the shortest valid
    path to reach the friend.

	Input:

    roads: A list of roads in the map
    stations: A list of stations in the map
    start: Your starting location in the map
    friendStart: Your friends starting location in the map
        
       
			
    Output: 
        A tuple containing the best path, as well as its weight and time cost

    
		Time complexity: O(R*Log(L)) R, number of roads
                                     L, number of locations
		Time complexity analysis : 

        Uses complexity of already defined functions
        O(R+L) + O(S) + O(L) + O(R + L) + O(R*log(L)) + O(L) + O(L)

        S is number of stations which is a subset of L
        O(R*log(L)) dominates all above terms
  
			
		Auxilary Space complexity: O(R + L)
        Space Complexity: O(R + L)

		Space complexity analysis: 

            aux: 
            4*O(R+L) + 2*O(L) + O(R) -> O(R + L)

            uses auxilary space complexity if already defined functions

            total: O(R + L)

            takes all roads and all stations as an input. This encompasses all roads (and all edges by proxy) O(R)
            the stations list is a subset of all locations O(L)

       
    """

    #Necessary for some testcases but not the assigment
    if friendStart == start:
        return (0,0,[start])
    
    basicGraph = create_graph_from_list(roads)
    #print(basicGraph)

    maxTime = set_stations_and_get_max_time(basicGraph, stations, friendStart)
    #print(basicGraph)

    
    #print(get_neighbours(basicGraph, 0))

    stateGraph = initialise_state_graph(basicGraph,maxTime)
    #print(stateGraph)

    validExits = create_state_graph(basicGraph,stateGraph,maxTime,start)
    #print(validExits)
    #print(stateGraph)
    
    if len(validExits) == 0:
        return None
    

    distance, predecessor,times = diijsktra(stateGraph, start, maxTime)
    #print(distance)
    #print(predecessor)
    #print(times)

    bestNode = find_best_paths_begining(validExits, distance, times)
    #print(bestNode)

    finalPath = find_final_path(predecessor,bestNode,maxTime)

    return (distance[bestNode],times[bestNode], finalPath)




    




         
            

    

        













if __name__ == "__main__":
    
    """
    def test_1(self):
        roads = [(0, 2, 10, 3), (1, 2, 5, 2), (2, 1, 15, 5), (2, 0, 12, 10)]
        stations = [(0, 5), (1, 5)]
        start = 2
        friendStart = 0
        expected_output = (12, 10, [2, 0])
        result = intercept(roads, stations, start, friendStart)
        self.assertEqual(result, expected_output)
    """
    """
    Me 1
    roads = [(0, 1, 10, 1), (1, 2, 20, 1), (2, 0, 30, 1)]
    stations = [(1, 1), (2, 1)]
    start = 0
    friendStart = 1
    """
    """
    Me 2:
    roads = [(0, 2, 10, 3), (1, 2, 5, 2), (2, 1, 15, 5), (2, 0, 12, 10)]
    stations = [(0, 2), (1, 2)]
    start = 2
    friendStart = 0
    """
    """
    roads = [(0, 1, 1, 1), (1, 0, 1, 1), (2, 1, 5, 1)]
    stations = [(0, 1), (1, 1)]
    start = 2
    friendStart = 0
    expected_output = (5, 1, [2, 1])

    roads = [(0, 1, 35, 3), (1, 0, 1, 1), (2, 0, 10, 5)]
    stations = [(0, 3), (1, 2)]
    start = 2
    friendStart = 0
    """
    """
    roads = [(0, 1, 3, 1), (1, 2, 3, 1), (2, 0, 3, 1), (0, 3, 10, 5), (2, 4, 2, 1), (3, 4, 1, 1), (4, 0, 5, 2)]
    stations = [(3, 2), (4, 2)]
    start = 0
    friendStart = 3
    expected_output = (11, 6, [0, 3, 4])
    """
    
    roads = [(0, 1, 1, 3), (0, 2, 1, 5), (1, 3, 2, 3), (2, 3, 2, 2)]
    stations = [(3, 2), (0, 2)]
    start = 0
    friendStart = 3

    roads = [(0, 1, 3, 1), (1, 2, 3, 1), (2, 0, 3, 1), (0, 3, 10, 5), (2, 4, 2, 1), (3, 4, 1, 1), (4, 0, 5, 2)]
    stations = [(4, 2), (3, 2)]
    start = 0
    friendStart = 3
    expected_output = (11, 6, [0, 3, 4])


    result = intercept(roads, stations, start, friendStart)
    print(result)


