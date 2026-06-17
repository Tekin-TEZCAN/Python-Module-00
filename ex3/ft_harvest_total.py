
def ft_harvest_total() -> None:
    first_day: int = int(input("Day 1 harvest: "))
    second_day: int = int(input("Day 2 harvest: "))
    third_day: int = int(input("Day 3 harvest: "))
    toplam: int = first_day + second_day + third_day
    print(f"Total harvest: {toplam}")
