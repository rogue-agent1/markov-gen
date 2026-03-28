#!/usr/bin/env python3
"""markov_gen - Generate text using Markov chains."""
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
    return ' '.join(result)

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: markov_gen.py FILE [-n WORDS] [--order N]"); return
    path = args[0]
    length = int(args[args.index('-n')+1]) if '-n' in args else 50
    order = int(args[args.index('--order')+1]) if '--order' in args else 2
    text = open(path).read()
    chain = build_chain(text, order)
    print(generate(chain, length, order))

if __name__ == '__main__': main()
