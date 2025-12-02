def part_1():
  with open("input.txt", "r") as file:
    for line in file:
      clean_line = line.strip()
      ranges = clean_line.split(",")
      running_sum = 0
      for r in ranges:
        start, end = r.split("-")
        for i in range(int(start), int(end) + 1):
          if is_invalid_id_part_1(i):
            running_sum += i
      print(running_sum)

def is_invalid_id_part_1(id):
  middle_index = len(str(id)) // 2
  left = str(id)[:middle_index]
  right = str(id)[middle_index:]
  return left == right


def part_2():
  running_sum = 0
  with open("input.txt", "r") as file:
    for line in file:
      clean_line = line.strip()
      ranges = clean_line.split(",")
      for r in ranges:
        start, end = r.split("-")
        for i in range(int(start), int(end) + 1):
          if is_invalid_id_part_2(i):
            running_sum += i
      print(running_sum)

def is_invalid_id_part_2(id):
  s = str(id)
  if len(s) <= 1:
    return False

  doubled = s + s
  middle = doubled[1:-1]
  return s in middle   

if __name__ == "__main__":
  part_1()
  part_2()