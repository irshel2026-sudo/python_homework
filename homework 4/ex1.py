def is_prime(n: int) -> bool:
    """აბრუნებს True-ს თუ რიცხვი მარტივია, False-ს წინააღმდეგ შემთხვევაში."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    test_numbers = [1, 2, 3, 4, 17, 25, 29, 97, 100]
    for num in test_numbers:
        print(f"is_prime({num}) -> {is_prime(num)}")
