import random

def stop_and_wait(n=100, p_error=0.1, p_ack_loss=0.05):
    rng = random.Random(42)
    sn = rn = sent = received = ok = 0
    while ok < n:
        sent += 1
        if rng.random() < p_error:
            continue  # Timeout: corrupted packet
        if sn == rn:
            received += 1
            rn = 1 - rn
        if rng.random() < p_ack_loss:
            continue  # Timeout: ACK lost
        if rn == 1 - sn:
            ok += 1
            sn = 1 - sn
    return ok, sent, received

if __name__ == '__main__':
    for p in [0.01, 0.05, 0.10, 0.20]:
        ok, sent, received = stop_and_wait(p_error=p)
        print(f'{p:.2f} | {ok} | {sent} | {sent-ok} | {100*ok/sent:.1f}%')
