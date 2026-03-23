
def ft_count_harvest_recursive():
    days_input = int(input("Days until harvest: "))
    def ft_day_writer(current_day):
        if current_day > days_input:
            print("Harvest time!")
            return
        print(f"Day {current_day}")

        ft_day_writer(current_day + 1)

    ft_day_writer(1)
