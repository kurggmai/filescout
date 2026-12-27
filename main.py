from pathlib import Path

global_flags_and_values = {
	"-type" : ["f", "d"],
	"-size" : f"{int}+{["mb", "b", "gb", "bi", "tb"]}"
}


def search():
	string = input()
	string = string.split()
	flags = {}
	flags = dict.fromkeys(string[::2])
	n = 1
	for name in flags:
		flags[name] = string[n]
		n += 2
		
	print(flags)


search()