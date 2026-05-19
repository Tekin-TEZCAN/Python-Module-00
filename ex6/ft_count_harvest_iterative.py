
def ft_count_harvest_iterative() -> None:
    x: int = int(input("Days until harvest: "))
    i: int = 1
    while (i <= x):
        print(f"Day {i}")
        i += 1
    print("Harvest time!")


if __name__ == "__main__":
    ft_count_harvest_iterative()
    ft_count_harvest_iterative()
    ft_count_harvest_iterative()
    ft_count_harvest_iterative()
