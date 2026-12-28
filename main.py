from re import fullmatch
from pathlib import Path
import re


VALID_FLAGS = {
	"-type" : r'^[fd]$',
}


def cleaner():
	string = input().lower().strip()
	string = string.split()
	flags = {}
	flags = dict.fromkeys(string[::2])
	n = 1

	for name in flags:
		if (name in VALID_FLAGS) and (valid := fullmatch(VALID_FLAGS[name], string[n]) is not None):
			flags[name] = string[n]
			n += 2
		else:
			return "Invalid sintaxis of command"

	return flags



def validator(VALID_FLAGS, value):
	match = fullmatch(VALID_FLAGS[value[0]], value[1])
	return match

print(cleaner())