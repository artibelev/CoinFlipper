import random
import matplotlib.pyplot as plt
import time

def coin_flipper(flips_n):
    flip_results = []

    print_answ = input("Would you like to print your results? Answer with y/n: ")
    list_answ = input("Would you like to store your answers in a list? (Will consume RAM). Answer with y/n: ")
    graphs_answ = input("Would you like to see graphs for your results? Answer with y/n: ")

    n_heads = 0
    n_tails = 0

    if flips_n > 0:
        start = time.time()
        for i in range(flips_n):
            flip_res = random.choice(["heads", "tails"])

            if flip_res == "heads":
                n_heads += 1
            else:
                n_tails+= 1
            
            if list_answ == "y":
                flip_results.append(flip_res)

            if print_answ == "y":
                print(flip_res)
            
            x = i % (flips_n // 100)

            if x == 0:
                print( i * 100 / flips_n, "% was completed")

            
        end = time.time()
        
        

        print("It took ", end - start, "to compute this simulation.")
        print("Here's the number of heads: ", n_heads, ". And here's the number of tails: ", n_tails, ".")

        counts = [n_heads, n_tails]
        categories = ["heads", "tails"]

        if graphs_answ == "y":
            fig, ax = plt.subplots()
            ax.bar(categories, counts)
            plt.show()

            fig, ax = plt.subplots()
            ax.pie(counts, labels = categories)
            plt.show()

    else:
        print("You're real dumb...")
    

while True:    
    user_answ = input("Hi, please enter the number of times you want the coin flip to happen (or q to quit): ")

    if user_answ == "q":
        break
    else:
        coin_flipper(int(user_answ))
    
    
    





