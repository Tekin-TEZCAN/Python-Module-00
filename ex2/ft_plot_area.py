# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plot_area.py                                     :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: ttezcan <ttezcan@student.42istanbul.com.tr> +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 22:23:20 by ttezcan            #+#    #+#             #
#   Updated: 2026/06/24 22:23:22 by ttezcan           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_plot_area() -> None:
    x: int = int(input("Enter length: "))
    y: int = int(input("Enter width: "))
    print(f"Plot area: {x*y}")
