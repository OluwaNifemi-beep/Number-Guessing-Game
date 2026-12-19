import random 
secert=random.randint (1,50) 
attempt = 5 
print (" Welcome to my  Number Guessing Game!") 
print ("I'm thing of a number between 1 and 50") 
while attempt > 0: 
   guess = int(input("\nEnter your guess: ")) 
if guess == secert: 
   print ("you guessed it you win!")  
else: 
   attempt=-1 
   if attempt >5: 
      print(" maximu attempt")  
      exit()
   print ("Try again next time")  
   