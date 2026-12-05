from ex2 import gcd


def lcm(a: int, b: int) -> int:
    """ითვლის და აბრუნებს ორი ნატურალური რიცხვის (10000-მდე) უმცირეს საერთო ჯერადს (LCM)."""
    if not (1 <= a <= 10000 and 1 <= b <= 10000):
        raise ValueError("ორივე რიცხვი უნდა იყოს ნატურალური 1-დან 10000-მდე.")

    return (a * b) // gcd(a, b)


if __name__ == "__main__":
    # ფუნქციის შემოწმება რამდენიმე მაგალითზე
    test_pairs = [(1000, 400), (500, 50), (12, 18), (7, 13)]
    for x, y in test_pairs:
        print(f"LCM of {x} and {y} is {lcm(x, y)}.")

    # მომხმარებლის მიერ შეყვანილი რიცხვების შემოწმება
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print(f"LCM of {a} and {b} is {lcm(a, b)}.")
