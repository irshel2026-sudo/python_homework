def gcd(a: int, b: int) -> int:
    """ითვლის და აბრუნებს ორი ნატურალური რიცხვის (10000-მდე) უდიდეს საერთო გამყოფს (GCD)."""
    if not (1 <= a <= 10000 and 1 <= b <= 10000):
        raise ValueError("ორივე რიცხვი უნდა იყოს ნატურალური 1-დან 10000-მდე.")

    while b != 0:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    # ფუნქციის შემოწმება რამდენიმე მაგალითზე
    test_pairs = [(1000, 400), (10000, 17), (48, 18), (81, 27)]
    for x, y in test_pairs:
        print(f"GCD of {x} and {y} is {gcd(x, y)}.")

    # მომხმარებლის მიერ შეყვანილი რიცხვების შემოწმება
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print(f"GCD of {a} and {b} is {gcd(a, b)}.")
