# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_count_harvest_iterative.py                       :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:23:41 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:23:45 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_count_harvest_iterative() -> None:
    x: int = int(input("Days until harvest: "))
    i: int = 1
    while (i <= x):
        print(f"Day {i}")
        i += 1
    print("Harvest time!")
