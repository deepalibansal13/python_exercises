def calculate_highest(bid):
      amount = 0
      key = ""
      for x in bid:
            if int(bid[x]) > amount:
                  amount = int(bid[x])
                  key = x

      print(f" Highest bid is {amount} placed by {key}")
            


bidding = {}

print (" Welcome to secret auction program !! ")
loop_tracker = 0

while loop_tracker == 0:
    user_inp = input("What is your name?")
    bid_amount = input("What is your bid amount ?")
    bidding[user_inp]=bid_amount
    more_bid_check = input("Are there more bidders? yes or no")
    print(more_bid_check)
    if more_bid_check.upper() == "NO":
            loop_tracker = 1
    if more_bid_check.upper() == "YES":
            print("\n"*20 )

calculate_highest(bidding)




     