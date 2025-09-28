def match_word(words):
    c = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            c += 1
            lst.append(word)
    print("List Of Word With First And Last Character Same", lst)
    return c
count = match_word(["ABC","CFC","ABA","XYZ","1221"])
print("Number of Words Having First And Last Character Same", count)