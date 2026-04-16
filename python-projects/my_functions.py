#Luke Prebola

def sums(numbers):
    """
    Asks for a list and outputs the sum of all the numbers in the list.
    """
    total = 0
    for i in numbers:
        total += i
    return total


def score(team, points):
    """
    Asks for a string which is a team name and an integer for the amounts of points they win by.
    Then outputs the team that will win the Super Bowl and by the given amount of points.
    """
    return ("The " + team + " will win the Super Bowl by " + str(points) + " points!")



#Function Calls

print(sums([1, 2, 3, 4, 5, 6, 7]))
print(sums([10, 11, 23, 85]))
print(sums([67, 93, 14, 34]))

print(score("Broncos", 13))
print(score("Rams", 12))
print(score("Seahawks", 3))