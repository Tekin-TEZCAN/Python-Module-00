# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_count_harvest_recursive.py                       :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:23:46 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:23:47 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_count_harvest_recursive_helper(x: int, i: int) -> None:
    print(f"Day {i}")
    if i < x:
        ft_count_harvest_recursive_helper(x, i + 1)


def ft_count_harvest_recursive() -> None:
    x: int = int(input("Days until harvest: "))
    ft_count_harvest_recursive_helper(x, 1)
    print("Harvest time!")
