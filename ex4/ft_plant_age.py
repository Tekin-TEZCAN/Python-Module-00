# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_age.py                                     :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:23:29 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:23:30 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_plant_age() -> None:
    x: int = int(input("Enter plant age in days: "))
    if (x > 60):
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
