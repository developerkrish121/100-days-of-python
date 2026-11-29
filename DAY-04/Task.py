# Rnadomization - Random Numbers

import random
# import my_module

# random_integer = random.randint(1,10)
# print(random_integer)

# print(my_module.my_favouate_number)

random_number_0_to_1 = random.random() * 10;
print(random_number_0_to_1)

random_heads_or_tail = random.randint(0,1)
print(random_heads_or_tail)
if random_heads_or_tail == 0:
    print("Heads")
else:
    print("Tails")
