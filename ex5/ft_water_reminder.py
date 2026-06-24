# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_water_reminder.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:23:33 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:23:40 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_water_reminder() -> None:
    x: int = int(input("Days since last watering: "))
    if (x > 2):
        print("Water the plants!")
    else:
        print("Plants are fine")
