corpus = {"play": 5, "plying": 3, "player": 2}

print("corpus", corpus)
print("Length of the corpus:", len(corpus))
for k in corpus.keys():
    print(k)
    
for v in corpus.values():
    print(v)

for[k, v] in corpus.items():
    print(k, v)
