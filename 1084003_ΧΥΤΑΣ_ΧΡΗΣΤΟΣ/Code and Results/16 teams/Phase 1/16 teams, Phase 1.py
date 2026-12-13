### ELECTRICAL AND COMPUTER ENGINEERING, UNIVERSITY OF PATRAS 
### Linear & Combinatorial Optimization
### OPTIMIZING THE 2023-2024 ENGLISH PREMIER LEAGUE FIXTURES SCHEDULE
### CHRISTOS CHYTAS, 1084003
### 16 TEAMS, PHASE 1

import pulp


# Defining the Teams, the number of the teams, and the number of the rounds for the championship.
num_teams = 16
num_rounds = 2*(num_teams-1)


teams = {
    
    "Aston Villa": 1,
    "Manchester City": 2,
    "Manchester United": 3,
    "Liverpool": 4,
    "Everton": 5,
    "Chelsea": 6,
    "Brentford": 7,
    "Fulham": 8,
    "Tottenham Hotspur": 9,
    "West Ham United": 10,
    "Arsenal": 11,
    "Bournemouth": 12,
    "Brighton & Hove Albion": 13,
    "Crystal Palace": 14,
    "Ipswich Town": 15,
    "Leicester City": 16,
    #"Newcastle United": 17,
    #"Nottingham Forest": 18,
    #"Southampton": 19,
    #"Wolverhampton Wanderers": 20
}




# Create the problem
prob = pulp.LpProblem("PremierLeagueSchedule", pulp.LpMinimize)


# Binary variables: x_ijr indicates if team i plays at home against team j in round r. In this case it takes the value '1'. Oterwise, it takes the value '0'.
x = pulp.LpVariable.dicts("x", (range(num_teams), range(num_teams), range(num_rounds)), 0, 1, pulp.LpBinary)


# Binary variables: h_ir indicates if team i plays at home in round r. In this case it takes the value '1'. Oterwise, it takes the value '0'.
h = pulp.LpVariable.dicts("h", (range(num_teams), range(num_rounds)))



### OBJECTIVE FUNCTION

prob += 0






### CONSTRAINTS: 

# 1. Each team plays exactly one match per round (MatchDay)
for i in range(num_teams):
    for r in range(num_rounds):
        prob += pulp.lpSum(x[i][j][r] + x[j][i][r] for j in range(num_teams) if j != i) == 1



# 2. Each team plays at home with every other team
for i in range(num_teams):
    for j in range(num_teams):
        if i != j:
            prob += pulp.lpSum(x[i][j][r] for r in range(num_rounds)) == 1


# 3. 2 teams play together exactly one time in the first half of the championship
for i in range(num_teams):
    for j in range(num_teams):
        if i != j:
            prob += pulp.lpSum(x[i][j][r] + x[j][i][r] for r in range(num_teams-1)) == 1



# 4. 2 teams play together exactly one time in the second half of the championship
for i in range(num_teams):
    for j in range(num_teams):
        if i != j:
            prob += pulp.lpSum(x[i][j][r] + x[j][i][r] for r in range(num_teams-1, num_rounds)) == 1



# # 5. Home game indicator
#for i in range(num_teams):
   # for r in range(num_rounds):
     #   prob += h[i][r] == pulp.lpSum(x[i][j][r] for j in range(num_teams) if j != i)



# # 6. Contraint to avoid home clash between Manchester United (1) and Manchester City (2)
#for r in range(num_rounds):
  # prob += h[1][r] + h[2][r] <= 1


# # 7. Contraint to avoid home clash between Liverpool (3) and Everton (4)
#for r in range(num_rounds):
 #   prob += h[3][r] + h[4][r] <= 1


# # 8. Contraint to avoid home clash between Brentford (5), Chelsea (6) and Fulham (7) (West London)
#for r in range(num_rounds):
   # prob += h[5][r] + h[6][r]  <= 1 # + h[7][r] <= 2


# # 9. Contraint to avoid home clash between Tottenham (8), Arsenal (9) and West Ham (10) (East London)
#for r in range(num_rounds): 
    #prob += h[8][r] + h[9][r] + h[10][r] <= 1


# # 10. A club can't start or finish the championship with 2 home or 2 away matches in a row.
# for i in range(num_teams):
#     prob += h[i][0] + h[i][1] == 1
#     prob += h[i][num_rounds-2] + h[i][num_rounds-1] == 1


# # # 11. No 2 teams can meet twice during the last 3 rounds of the first half and during the first 3 rounds of the second half.
#for i in range(num_teams):
  #  for j in range(num_teams):
    #    if i != j: 
     #       prob += pulp.lpSum(x[i][j][r] + x[j][i][r] for r in range(num_teams-3, num_teams+1)) <= 1


# # # 12. No team can play more than 2 in a row home or away matches
#for i in range(num_teams):
  #  for r in range(num_rounds - 2):
  #      prob += h[i][r] + h[i][r+1] + h[i][r+2] <= 2
  #      prob += h[i][r] + h[i][r+1] + h[i][r+2] >= 1


# # # 13. If a team is playing home in Boxing Day, then they play away on New Year's eve or an equivalent date.
# # # (Boxing Day is MatchDay 18, so 17 in our case since the count starts from 0, and the next one is MatchDay 19, so 18 here)
#for i in range(num_teams):
   # prob += h[i][17] + h[i][18] == 1


# # 14. Make sure that a team is not playing themselves
for i in range(num_teams):
    for r in range(num_rounds):
        prob += x[i][i][r] == 0









# Solving the problem with the Coin-or branch and cut (CBC) method
solver = pulp.PULP_CBC_CMD(msg=True)
prob.solve(solver)




# Print the results

print("Status:", pulp.LpStatus[prob.status])
if prob.status == pulp.LpStatusOptimal:
    for r in range(num_rounds):
        print(f"MatchDay {r + 1}")
        for i in range(num_teams):
            for j in range(num_teams):
                if i != j and pulp.value(x[i][j][r]) == 1:
                    #team_name1 = None
                    #team_name2 = None
                    for name, id in teams.items():
                        if id == i+1:
                            team_name1 = name
                        if id == j+1:
                            team_name2 = name
                    if team_name1 is not None and team_name2 is not None:
                        print(f"{team_name1} vs {team_name2}")
        print()
else:
    print("No optimal solution found.")
#
#print(prob)
