def US_Elections():

    from sys import stdin

    dict_candidate_votes = {}
    line = stdin.readline().rstrip()
    while line:
        candidate, votes = line.split()
        dict_candidate_votes[candidate] = dict_candidate_votes.get(candidate, 0) +\
                                          int(votes)
        line = stdin.readline().rstrip()

    print("\n".join(f"{candidate} {dict_candidate_votes[candidate]}" for \
                    candidate in sorted(dict_candidate_votes.keys())))

    
US_Elections()
