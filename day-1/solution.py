def part_1():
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









def part_2():
  arrow = 50
  zero_crossings = 0

  with open("input.txt", "r") as file:
    for line in file:
      value = line.strip()
      direction = value[0]
      step = int(value[1:])

      full = step // 100
      zero_crossings += full
      r = step % 100

      if direction == "R":
        total = arrow + r
        arrow = total % 100
        zero_crossings += abs(total // 100)
      else:
        total = arrow - r
        old_arrow = arrow 
        arrow = total % 100
        if old_arrow != 0:
          zero_crossings += abs(total // 100)
          if total == 0:
            zero_crossings += 1

  print(zero_crossings)





if __name__ == "__main__":
  part_1()
  part_2()