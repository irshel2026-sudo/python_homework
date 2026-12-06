import math
import random


def estimate_pi(n: int) -> None:
    """მონტე-კარლოს მეთოდით აფასებს პი (pi) რიცხვს და ბეჭდავს 4 * counter / n-ს."""
    counter = 0
    for _ in range(n):
        a = random.random()
        while a == 0:
            a = random.random()
        b = random.random()
        while b == 0:
            b = random.random()

        if math.sqrt(a ** 2 + b ** 2) <= 1:
            counter += 1

    print(f"n = {n}: {4 * counter / n}")


if __name__ == "__main__":
    for count in [10, 1000, 100000, 10000000]:
        estimate_pi(count)

# ახსნა:
# n-ის ზრდასთან ერთად მიღებული შედეგი უახლოვდება პი (π ≈ 3.14159...) რიცხვს.
# შემთხვევითი (a, b) წერტილები თანაბრად ნაწილდება 1x1 კვადრატში (ფართობი = 1).
# პირობა sqrt(a^2 + b^2) <= 1 ნიშნავს, რომ წერტილი მოხვდა 1 რადიუსიანი წრის
# პირველ მეოთხედში, რომლის ფართობია (π * 1^2) / 4 = π / 4.
# შესაბამისად, counter / n ≈ π / 4, საიდანაც 4 * counter / n ≈ π (დიდ რიცხვთა კანონით).
