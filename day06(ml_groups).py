
# Study hours per week for eight students
# No labels are given

hours = [1, 2, 2, 3, 9, 10, 11, 12]

# Initial centre points
centres = [hours[0], hours[1]]

# Repeat the grouping process 4 times
for round_number in range(1, 5):

    groups = [[], []]

    for value in hours:

        first = abs(value - centres[0])
        second = abs(value - centres[1])

        if first <= second:
            groups[0].append(value)
        else:
            groups[1].append(value)

    # Update centre points
    centres = [
        round(sum(group) / len(group), 1)
        for group in groups
    ]

    print("Round", round_number, groups, "centres", centres)
