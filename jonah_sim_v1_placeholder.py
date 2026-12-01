import numpy as np
from collections import Counter

# PLACEHOLDER TREE - after more reading replace with more decisions and weights 

tree = {
    "call": {
        "verse": "1:3", 
        "options": { 
            "flee": {"weight": 6, "next": "storm"}, 
            "obey": {"weight": 2, "next": "sermon"},
            "argue": {"weight": 3, "next": "sermon"},
        }, 
    }, 
    "storm": {
        "verse": "1:12", 
        "options": {
            "confess": {"weight": 5, "next": "sermon"},
            "silent": {"weight": 2, "next": "END: drowned"},
        },
    },
    "sermon": {
        "verse": "3:4",
        "options": {
            "repent": {"weight": 4, "next": "END: Nineveh saved"},
            "ignore": {"weight": 1, "next": "END: Nineveh destroyed"},
        }
    }
}


def pick(decision_name): 
    options = tree[decision_name]["options"] 
    names = list(options.keys())
    weights = [options[n]["weight"] for n in names]
    probs = np.random.dirichlet(weights)
    return str(np.random.choice(names, p = probs))

#test

# print(Counter(pick("call") for _ in range(10000)))


# one full story 

def tell_story(): 
    node = "call"
    path = []
    while not node.startswith("END:"): 
        choice = pick(node)
        path.append(choice)
        node = tree[node]["options"][choice]["next"]
    return path, node

print(tell_story())

def run(n=20000):
    endings = Counter()
    paths = Counter()
    for _ in range(n):
        path, end = tell_story()
        endings[end] += 1
        paths[" → ".join(path)] += 1
    return endings, paths

if __name__ == "__main__":
    n = 20000
    endings, paths = run(n)
    print("Endings:")
    for end, count in endings.most_common():
        print(f"  {end}: {count/n:.1%}")
    print("Top paths:")
    for p, count in paths.most_common(5):
        print(f"  {p}: {count/n:.1%}")




