def get(score):
    
    if score <0 or score > 10 :
        return ("Invalid input. Please enter a number between 0 and 10.")
        return None 

    
    elif score == 0:
        return None
    elif score < 4:
        return "Low"
    elif score < 7:
        return "Medium"
    elif score < 9:
        return "High"                       
    elif score  <=  10:
        return "Critical"

def main():
    while True:
      score = input("Score or 'quit': to exit: ")
      if score.lower() == 'quit':
          break
      try:
          y = float(score)
      except ValueError:
          print("Invalid input. Please enter a number between 0 and 10.")
          continue
      results = get(y)
      print (results)
      
if __name__ == "__main__":
    main() 
              
          
