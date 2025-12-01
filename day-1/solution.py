def main():
  arrow = 50

  zero_count = 0

  with open("input.txt", "r") as file:
    for line in file:
      value = line.strip()
      direction = value[0]
      step = int(value[1:])

      if direction == "R":
        arrow = (arrow + step) % 100
      else:
        arrow = abs((arrow - step) % 100)
      
      if arrow == 0:
        zero_count += 1
  
  print(zero_count)






if __name__ == "__main__":
  main()