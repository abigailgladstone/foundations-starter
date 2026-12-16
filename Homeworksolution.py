# ------------------------------------------------------
#        Name: (solutions)
#       Peers: (add any collaborators)
#  References: (add any refrences here)
# ------------------------------------------------------

#Task 1
def get_goods():
    """ This function asks the user for baked good
    items until they no longer want to add them. """
    goods_list = []
    while True:
        goods_name = input(" give me a baked good name: ")
        ask = input ("would you like to add more baked goods (y/n) ")
        goods_list.append(goods_name)
        if ask == "y" or ask == "Y":
            continue
        else: # The only way to exit the loop is for the user to want to
            break
    return goods_list # allows these values to be used again in other places


#task 2
def get_prices(a_list):
    """this function uses a list to match user inputed
    prices per item in the list it is called with. (hint: when calling this function call it with goods_list)  """
    goods_prices_list =[]
    for i in range(len(a_list)): #the loop will only run for as many baked goods were inputed
        goods_price = float(input(f" what is the price of {a_list[i]} "))
        goods_prices_list.append(goods_price)
    return goods_prices_list

#Task 3
def main():
    """" This function allows you to call the other functions and
    for them to be run in a specific order"""
    goods_list = get_goods()
    goods_prices_list = get_prices(goods_list)
    goods_dict = {} # having a dictionary allows for to values to be connected
    for i in range(len(goods_list)):
        goods_dict[goods_list[i]] = goods_prices_list[i] # matches each baked good to their price, then stores it
    goods_prices_list.sort(reverse = True) # sorts the list in reverse order, so highest first
    for key, value in goods_dict.items():
        if value == goods_prices_list[-1]: # using an index of -1 allows you access the last value of a list with out knowing how many values are in the list
            print(f" the cheapest baked good is {key} it costs {value}")
        elif value == goods_prices_list[0]: # using an index of 0 allows you tp acess the first value 
            print(f" the most expensive baked good is {key} it costs {value}")   

#do not edit past this line   
if __name__ =="__main__":
    main()