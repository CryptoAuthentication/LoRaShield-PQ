import csv
import hashlib
import os
import platform
import random
from math import exp
from statistics import mean, median
from time import perf_counter_ns

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from ecdsa import NIST256p
from kyber_py.kyber import Kyber512


TRIALS = 100
WARMUP = 10
Q = 23_068_673
N = 2048
SIGMA = 3.2


def characteristic(coefficients):
    lower = Q // 4
    upper = Q - lower
    return bytes(int(lower < x % Q < upper) for x in coefficients)


def reconcile(coefficients, hint):
    offset = (Q - 1) // 2
    return bytes(
        ((x + bit * offset) % Q) % 2
        for x, bit in zip(coefficients, hint, strict=True)
    )


def simulated_puf(device_seed, challenge):
    return hashlib.sha256(device_seed + challenge).digest()


def fuzzy_generate(response):
    """Demo only. Each response bit is supplied as three noisy readings."""
    recovered = bytes(int(sum(group) >= 2) for group in response)
    return hashlib.sha256(recovered).digest()


def benchmark(name, operation, writer):
    for _ in range(WARMUP):
        operation()

    samples_ns = []
    for trial in range(1, TRIALS + 1):
        start = perf_counter_ns()
        operation()
        elapsed_ns = perf_counter_ns() - start
        samples_ns.append(elapsed_ns)

    writer.writerows(
        (name, trial, elapsed_ns, elapsed_ns / 1_000_000)
        for trial, elapsed_ns in enumerate(samples_ns, start=1)
    )

    print(
        f"{name:<30} "
        f"{mean(samples_ns) / 1_000_000:>12.6f} "
        f"{median(samples_ns) / 1_000_000:>12.6f}"
    )


def main():
    rng = random.SystemRandom()

    # Sample one polynomial from a truncated discrete Gaussian.
    bound = round(6 * SIGMA)
    gaussian_values = list(range(-bound, bound + 1))
    gaussian_weights = [
        exp(-(x * x) / (2 * SIGMA * SIGMA)) for x in gaussian_values
    ]

    generator = NIST256p.generator
    point_a = generator * rng.randrange(1, NIST256p.order)
    point_b = generator * rng.randrange(1, NIST256p.order)
    scalar = rng.randrange(1, NIST256p.order)

    public_key, secret_key = Kyber512.keygen()
    shared_secret, ciphertext = Kyber512.encaps(public_key)
    assert Kyber512.decaps(secret_key, ciphertext) == shared_secret

    aes = AESGCM(AESGCM.generate_key(bit_length=128))
    plaintext = os.urandom(64)
    associated_data = os.urandom(16)
    nonces = iter(os.urandom(12) for _ in range(TRIALS + WARMUP))
    decryption_nonce = os.urandom(12)
    sealed = aes.encrypt(decryption_nonce, plaintext, associated_data)
    assert aes.decrypt(decryption_nonce, sealed, associated_data) == plaintext

    hash_input = os.urandom(64)
    coefficients = [rng.randrange(Q) for _ in range(N)]
    hint = characteristic(coefficients)

    device_seed = os.urandom(32)
    challenge = os.urandom(16)
    response = simulated_puf(device_seed, challenge)
    repeated_readings = [
        (bit, bit, bit ^ rng.randrange(2))
        for byte in response
        for shift in range(8)
        for bit in [(byte >> shift) & 1]
    ]

    operations = {
        "Gaussian sampling (256 coeff.)": lambda: rng.choices(
            gaussian_values, weights=gaussian_weights, k=N
        ),
        "P-256 point multiplication": lambda: point_a * scalar,
        "Kyber512 encapsulation": lambda: Kyber512.encaps(public_key),
        "Kyber512 decapsulation": lambda: Kyber512.decaps(secret_key, ciphertext),
        "AES-128-GCM encryption": lambda: aes.encrypt(
            next(nonces), plaintext, associated_data
        ),
        "AES-128-GCM decryption": lambda: aes.decrypt(
            decryption_nonce, sealed, associated_data
        ),
        "SHA-256 (64 bytes)": lambda: hashlib.sha256(hash_input).digest(),
        "P-256 point addition": lambda: point_a + point_b,
        "Characteristic Phi (demo)": lambda: characteristic(coefficients),
        "Reconciliation Omega (demo)": lambda: reconcile(coefficients, hint),
        "PUF response (simulated)": lambda: simulated_puf(device_seed, challenge),
        "Fuzzy recovery + hash (demo)": lambda: fuzzy_generate(repeated_readings),
    }

    print(f"Platform: {platform.platform()}")
    print(f"Python: {platform.python_version()}")
    print(f"Trials per operation: {TRIALS}\n")
    print(f"{'Operation':<30} {'Mean (ms)':>12} {'Median (ms)':>12}")

    with open("operation_timings.csv", "w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(("operation", "trial", "elapsed_ns", "elapsed_ms"))
        for name, operation in operations.items():
            benchmark(name, operation, writer)

    print("\nRaw measurements saved to operation_timings.csv")


if __name__ == "__main__":
    main()