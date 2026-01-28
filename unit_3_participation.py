import random

elf_first: list[str] = ["Kendel", "Elen", "Vulre", "Nym", "Caliu", "Taenaran", "Alaion", "Eltaor", "Selanar", "Rychell"]
elf_last: list[str] = ["Inaneiros", "Venfiel", "Zylneiros", "Araris", "Sarkas", "Petvaris", "Ianbella", "Wranra", "Qikalyn", "Cairoris"]



for x in range(len(elf_first)):
    first_choice: str = elf_first.pop(random.randint(0,(len(elf_first)-1)))
    last_choice: str = elf_last.pop(random.randint(0,(len(elf_last)-1)))
    print(f'Your Elf name is: {first_choice} {last_choice}')

