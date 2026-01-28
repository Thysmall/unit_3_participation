import random

elf_first: list[str] = ["Kendel", "Elen", "Vulre", "Nym", "Caliu", "Taenaran", "Alaion", "Eltaor", "Selanar", "Rychell"]
elf_last: list[str] = ["Inaneiros", "Venfiel", "Zylneiros", "Araris", "Sarkas", "Petvaris", "Ianbella", "Wranra", "Qikalyn", "Cairoris"]

first_choice: str = random.choice(elf_first)
last_choice: str = random.choice(elf_last)

print(f'Your Elf name is: \n{first_choice} {last_choice}')