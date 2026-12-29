#Please do not add any imports
#This particularly includes numpy!
import math

############################## PROBLEM 1 ######################################

#This function should take a matrix with your payoffs for the game and your
#opponent's current strategy and compute your expected utility for each action.
#This will be useful in implementing the learning dynamics
def expectedValues(game,opponentStrategy):
    "Your Code Here!"
    return [sum(row[j] * opponentStrategy[j] for j in range(len(opponentStrategy))) for row in game]

############################## PROBLEM 2 ######################################

#This function should implement one iteration of best response dynamics for
#a player.  It takes that players's payoff matrix and the opponent's strategy
#and returns a best response
def bestResponseDynamics(game,opponentStrategy):
    "Your Code Here!"
    values = expectedValues(game,opponentStrategy)
    bestValue = values.index(max(values))

    return [1.0 if i == bestValue else 0.0 for i in range(len(values))]

############################## PROBLEM 3 ######################################

#This class should implement fictitious play for one player.
class FictitiousPlay:
    #You shouldn't need to change __init__
    def __init__(self,game):
        self.history = [0.0 for i in range(len(game[0]))]
        self.game = game

    #This should perform one iteration of fictitious play
    #The argument is your opponent's more recent strategy
    #You have access to self.game (your payoffs)
    #and self.history (a list to track your opponent's history)
    #You should return the updated strategy
    def updateStrategy(self, opponentStrategy):
        "Your Code Here!"
        for i in range(len(self.history)):
            self.history[i] += opponentStrategy[i]

        total = sum(self.history)
        n = len(self.history)

        if total > 0:
            belief = [h / total for h in self.history]
        else:
            belief = [1.0 / n for _ in range(n)]
        
        return bestResponseDynamics(self.game, belief)

############################## PROBLEM 4 ######################################

#This class should implement smoothed fictitious play for one player.
class SmoothedFictitiousPlay:
    #You shouldn't need to change __init__
    def __init__(self,game,gamma):
        self.history = [0.0 for i in range(len(game[0]))]
        self.game = game
        self.gamma = gamma

    #This should perform one iteration of smoothed fictitious play
    #The argument is your opponent's more recent strategy
    #You have access to self.game (your payoffs)
    #self.history (a list to track your opponent's history)
    #and self.gamma (see slides for what this does)
    #You should return the updated strategy
    def updateStrategy(self, opponentStrategy):
        "Your Code Here!"
        for i in range(len(self.history)):
            self.history[i] += opponentStrategy[i]

        total = sum(self.history)
        n = len(self.history)

        if total > 0:
            belief = [h / total for h in self.history]
        else:
            belief = [1.0 / n for _ in range(n)]

        values = expectedValues(self.game, belief)
        m = max(values)
        weights = [math.exp((v - m) / self.gamma) for v in values]
        s = sum(weights)

        return [w / s for w in weights]

############################## PROBLEM 5 ######################################

#This class should implement regret matching for one player.
class RegretMatching:
    #You shouldn't need to change __init__
    def __init__(self,game):
        self.regretSums = [0.0 for i in range(len(game[0]))]
        self.game = game

    #You may optionally want to implement this helper function
    #It should convert your current regret sums to a strategy
    #My implementation of updateStrategy calls it twice
    def regretSumsToStrategy(self):
        "Your Code (Optionally) Here!"
        pos = [max(r, 0.0) for r in self.regretSums]
        total = sum(pos)
        n = len(pos)

        if total > 0:
            return [p / total for p in pos]

        return [1.0 / n for _ in range(n)]

    #This should perform one iteration of regret matching
    #The argument is your opponent's more recent strategy
    #You have access to self.game (your payoffs)
    #and self.regretSums (a list to track your regret sums)
    #You should return the updated strategy
    def updateStrategy(self, opponentStrategy):
        "Your Code Here!"
        current = self.regretSumsToStrategy()
        values = expectedValues(self.game, opponentStrategy)
        utility = sum(current[i] * values[i] for i in range(len(values)))

        for i in range(len(values)):
            self.regretSums[i] += values[i] - utility
        
        return self.regretSumsToStrategy()

############################## PROBLEM 6 ######################################

#Give priors so that Matching Pennies does not reach
#steady state with fictitious play but the empirical distribution converges    
#
#MatchingPenniesP1 = [[1,-1],[-1,1]] (defined in autograder)
#MatchingPenniesP2 = [[-1,1],[1,-1]] (defined in autograder)
MPPrior1 = [1.0, 0.0]
MPPrior2 = [1.0, 0.0]

############################## PROBLEM 7 ######################################

#Give priors so that the Shapley game's empircal distribution
#does not converge with fictitious play
#
#ShapleyGame = [[0,0,1],[1,0,0],[0,1,0]] (defined in autograder)
ShapleyPrior1 = [1.0, 0.0, 0.0]
ShapleyPrior2 = [0.0, 1.0, 0.0]

############################## PROBLEM 8 ######################################

#Give a game and priors so that best response self-play does not converge to
#the pure Nash equilibrium (0,0) but fictitious play
#reaches it as a steady state
#
P8Game1 = [[1, 0.5, 0.5, 0.5], [0, 0, -1, 1], [0, 1, 0, -1], [0, -1, 1, 0]]
P8Game2 = [[1, 0.5, 0.5, 0.5], [0, 0, -1, 1], [0, 1, 0, -1], [0, -1, 1, 0]]
P8Prior1 = [0.0, 1.0, 0.0, 0.0]
P8Prior2 = [0.0, 0.0, 1.0, 0.0]

############################## PROBLEM 9 ######################################

#Give a game and priors so that best response self-play converges to
#the pure Nash equilibrium (0,0) but fictitious play
#does not reach it as a steady state
#
P9Game1 = [[1, 1], [0, 0]]
P9Game2 = [[1, 0], [0, 1000000]]
P9Prior1 = [1.0, 0.0]
P9Prior2 = [0.0, 1.0]

############################## PROBLEM 10 ######################################

#Give a 2x2 game and priors so that smoothed fictitious play converges to a
#mixed Nash equilirbium in its current strategy but regret matching does not
#(both with converge in their empirical distribution)
#
P10Game1 = [[1, -1], [-1, 1]]
P10Game2 = [[-1, 1], [1, -1]]
P10Prior1 = [1.0, 0.0]
P10Prior2 = [1.0, 0.0]

############################## PROBLEM 11 ######################################

#This class should implement optimistic regret matching for one player.
class OptimisticRegretMatching:
    #You shouldn't need to change __init__
    def __init__(self,game):
        self.regretSums = [0.0 for i in range(len(game[0]))]
        self.lastRegrets = [0.0 for i in range(len(game[0]))]
        self.game = game

    #You may optionally want to implement this helper function
    #It should convert your current regret sums to a strategy
    #My implementation of updateStrategy calls it twoce
    def regretSumsToStrategy(self):
        "Your Code (Optionally) Here!"
        pos = [max(r, 0.0) for r in self.regretSums]
        total = sum(pos)
        n = len(pos)

        if total > 0:
            return [p / total for p in pos]

        return [1.0 / n for _ in range(n)]

    #This should perform one iteration of regret matching
    #The argument is your opponent's more recent strategy
    #You have access to self.game (your payoffs)
    #self.regretSums (a list to track your regret sums)
    #and self.lastRegrets (save your regrets here before you return!)
    #You should return the updated strategy
    def updateStrategy(self, opponentStrategy):
        "Your Code Here!"
        current = self.regretSumsToStrategy()
        values = expectedValues(self.game, opponentStrategy)
        utility = sum(current[i] * values[i] for i in range(len(values)))
        regrets = [values[i] - utility for i in range(len(values))]

        for i in range(len(values)):
            self.regretSums[i] += 2 * regrets[i] - self.lastRegrets[i]

        self.lastRegrets = regrets
        return self.regretSumsToStrategy()
