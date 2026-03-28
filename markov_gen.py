#!/usr/bin/env python3
"""markov_gen - Markov chain text generator."""
import sys, random, collections

def build_chain(text, order=2):
    words = text.split()
    chain = collections.defaultdict(list)
    for i in range(len(words) - order):
        key = tuple(words[i:i+order])
        chain[key].append(words[i+order])
    return chain

def generate(chain, length=50, order=2):
    key = random.choice(list(chain.keys()))
    result = list(key)
    for _ in range(length):
        if key not in chain: key = random.choice(list(chain.keys()))
        next_word = random.choice(chain[key])
        result.append(next_word)
        key = tuple(result[-order:])
    return " ".join(result)

if __name__ == "__main__":
    if len(sys.argv) < 2: print("Usage: markov_gen <file> [words] [order]"); sys.exit(1)
    with open(sys.argv[1]) as f: text = f.read()
    length = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    order = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    chain = build_chain(text, order)
    print(generate(chain, length, order))
