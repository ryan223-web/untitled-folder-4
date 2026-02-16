#!/usr/bin/env python3
def validate_age(s: str):
	"""Validate the input string as an age.

	Returns a tuple (age:int or None, error_message:str or None).
	"""
	s = s.strip()
	if s == "":
		return None, "No input provided."
	try:
		age = int(s)
	except ValueError:
		return None, "Not an integer."
	if age < 0:
		return None, "Age cannot be negative."
	if age > 130:
		return None, "Age value is unrealistic."
	return age, None


def main():
	try:
		s = input("Enter your age: ")
	except EOFError:
		print("Error: No input received.")
		return

	age, err = validate_age(s)
	if err:
		print(f"Error: {err}")
		return

	print(f"Age entered is valid: {age}")
	if age % 2 == 0:
		print("The age is even.")
	else:
		print("The age is odd.")


if __name__ == "__main__":
	main()

