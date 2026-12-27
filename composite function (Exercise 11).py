def analyze_scores(scores):

    print(sum(scores) / len(scores))
    print(max(scores))
    print(min(scores))

    pass_num = 0

    for n in scores:
        if n >= 15:
            pass_num += 1

    print(pass_num)

analyze_scores([15, 18, 12, 20])