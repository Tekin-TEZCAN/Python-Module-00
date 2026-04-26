
def ft_count_harvest_recursive_helper(x: int):
    i = 1
    while (i <= x):
        print(f"Day {i}")
        i += 1


def ft_count_harvest_recursive():
    x = int(input("Days until harvest: "))
    ft_count_harvest_recursive_helper(x)
    print("Harvest time!")


if __name__ == "__main__":
    ft_count_harvest_recursive()
