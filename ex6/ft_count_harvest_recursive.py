
def ft_count_harvest_recursive_helper(x: int, i: int) -> None:
    print(f"Day {i}")
    if i < x:
        ft_count_harvest_recursive_helper(x, i + 1)


def ft_count_harvest_recursive() -> None:
    x: int = int(input("Days until harvest: "))
    ft_count_harvest_recursive_helper(x, 1)
    print("Harvest time!")
