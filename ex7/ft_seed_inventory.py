# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_seed_inventory.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:23:49 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:23:51 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if (unit == "packets"):
        print(f"{seed_type.capitalize()} seeds: {quantity} packets available.")
    elif (unit == "grams"):
        print(f"{seed_type.capitalize()} seeds: {quantity} grams total.")
    elif (unit == "area"):
        print(f"{seed_type.capitalize()} seeds: covers {quantity} "
              f"square meters.")
    else:
        print("Unknown unit type")
