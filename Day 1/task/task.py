def calculate_love_score(name1,name2):
    score1 = 0
    score2 = 0
    for letter in "love":
        for n in name1:
            if n == letter:
                score1 += 1
        for n in name2:
            if n == letter:
                score1 += 1

    for letter in "true":
        for n in name1:
            if n == letter:
                score2 += 1
        for n in name2:
            if n == letter:
                score2 += 1
    output = str(score1)+str(score2)
    print(output)

name1 = input("enter first name:\n").lower()
name2 = input("enter second name:\n").lower()

calculate_love_score(name1,name2)