# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    
    "*** YOUR CODE HERE ***"    
    explored = [] # 방문한 위치를 저장할 리스트
    frontier = util.Stack() #경로 스택?
    
    frontier.push((problem.getStartState(), [])) #스택에 (시작 위치, 시작 경로) 초기화
    
    while True:
        if frontier.isEmpty(): #스택이 비었으면 종료
            return False
        
        current_state, current_path = frontier.pop() #스택에서 현재위치, 현재경로 pop
        
        if problem.isGoalState(current_state): #현재 위치가 목표 위치에 있으면 현재 경로 리턴
            return current_path
        
        if current_state not in explored: #방문 리스트에 현재 위치가 없으면 리스트에 추가
            explored.append(current_state)
        
            for successor, action, stepCost in problem.getSuccessors(current_state):
                #현재 위치에서 갈 수 있는 위치(후계자), 방향, 비용 받음
                if successor not in explored: # 그 후계자가 방문하지 않았다면 스택에 넣음
                    frontier.push((successor, (current_path + [action])))
                
    return []
    

def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    explored = [] # 방문한 위치를 저장할 리스트
    frontier = util.Queue() #bfs이므로 큐 사용함.
    
    frontier.push((problem.getStartState(), []))
    
    while True:
        if frontier.isEmpty():
            return False
        
        current_state, current_path = frontier.pop()
        
        if problem.isGoalState(current_state):
            return current_path
        
        if current_state not in explored:
            explored.append(current_state)
        
            for successor, action, stepCost in problem.getSuccessors(current_state):
                if successor not in explored:
                    frontier.push((successor, (current_path + [action])))
                
    return []
        
    

def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    explored = []
    frontier = util.PriorityQueue() #우선순위 큐 사용
    
    frontier.push((problem.getStartState(), [], 0) , 0) #코스트를 0으로 초기화
    
    while True:
        if frontier.isEmpty():
            return False
        
        current_state, current_path, current_cost = frontier.pop()
                
        if problem.isGoalState(current_state):
            return current_path
        
        if current_state not in explored:
            explored.append(current_state)
            
            for successor, action, stepCost in problem.getSuccessors(current_state):
                if successor not in explored:
                    frontier.push((successor, (current_path + [action]), current_cost + stepCost), current_cost + stepCost)
            
    return []

                    

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    explored = []
    frontier = util.PriorityQueue()
    
    frontier.push((problem.getStartState(), [], 0), heuristic(problem.getStartState(), problem)) #휴리스틱 추가
    
    while True:
        if frontier.isEmpty():
            return False
        
        current_state, current_path, current_cost = frontier.pop()
        
        if problem.isGoalState(current_state):
            return current_path
        
        if current_state not in explored:
            explored.append(current_state)
            
            for successor, action, stepCost in problem.getSuccessors(current_state):
                if successor not in explored:
                    frontier.push((successor, (current_path + [action]), current_cost + stepCost), current_cost + stepCost + heuristic(successor, problem)) #마찬가지로 후계자에 휴리스틱을 더해줌

            
    return []
    


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
