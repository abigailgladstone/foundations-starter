""" Objective

For this homework you will need to complete 3 tasks
1. Fill in the code for get_goods(): function and call it in main
2. Fill in the code for get_prices(a_list): function and call it in main
3. Set up main to call thse functions in the correct order and creat a loop to finish the tasks.


Task 1: get_goods
The purpose of this function is to collect baked good items from a user
-have the user input a baked good item and store it in a list
-ask the user if they want to add more baked goods, continue this till the user no longer wants to add.
-return the stored list

Task 2: Get_prices
The purpose of this function is to collect prices for each baked good item
-set up the function such that is called with a variable
-itterate over every baked good and ask the user for the price of that baked good
-store each new price in a new list
-return the stored list
Task 3: main()
The purpose of this function is to call the other functions and have all local variables available
- Create a dictionary that stores the two sets of data such that the baked goods is the key and the price is the value
- find then the value is least and print which baked good is cheapest
-find when the value is highest and print which baked good is most expensive
example output:
 give me a baked good name: cake
would you like to add more baked goods (y/n) y
 give me a baked good name: cookie
would you like to add more baked goods (y/n) y
 give me a baked good name: brownie
would you like to add more baked goods (y/n) y
 give me a baked good name: pie
would you like to add more baked goods (y/n) y
 give me a baked good name: mousse
would you like to add more baked goods (y/n) y
 give me a baked good name: donut
would you like to add more baked goods (y/n) n
 what is the price of cake 3.45
 what is the price of cookie 1.25
 what is the price of brownie 4.50
 what is the price of pie 45
 what is the price of mousse 15.50
 what is the price of donut 2.35
 the cheapest baked good is cookie it costs 1.25
 the most expensive baked good is pie it costs 45.0
Learning outcomes
- To Learn how to append a list inside a loop
- To learn how to use a local variable in a seperate function
- To learn how to itterate over a dictionary in order to find a certain variable
"""