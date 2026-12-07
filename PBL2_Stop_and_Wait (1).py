import random

def simulate(p, n=1000, seed=42):
    rng = random.Random(seed)
    sent = 0
    for _ in range(n):
        while True:
            sent += 1
            if rng.random() >= p:
                break
    return sent, sent-n, sent*0.2

if __name__ == '__main__':
    for p in (0.05, 0.10):
        print(p, simulate(p), 'Expected:', 1000/(1-p))
