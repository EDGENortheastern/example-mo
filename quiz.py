import random # for random number generation

def quiz(num1,num2):
    '''
    collects user answers
    '''
    user_answer = int(input(f"What is {num1} + {num2}?"))
    return user_answer

def rand_nums_gen():
    random1 = random.randint(0, 10)
    random2 = random.randint(0, 10)
    answer = random1 + random2
    return random1, random2, answer

for i in range(0, 3):
    random1 ,random2, answer = rand_nums_gen()
    if quiz(random1 ,random2) == answer:
        print("Good Maths")
    else:
        print("😮")