import build_data
import sys
from hw3_tests import reduced_data

# print(len(build_data.get_data()))
data = build_data.get_data()
length = len(data)

valid_fields = [
  "Education.Bachelor's Degree or Higher",
  "Education.High School or Higher",
  "Ethnicities.American Indian and Alaska Native Alone",
  "Ethnicities.Asian Alone",
  "Ethnicities.Black Alone",
  "Ethnicities.Hispanic or Latino",
  "Ethnicities.Native Hawaiian and Other Pacific Islander Alone",
  "Ethnicities.Two or More Races",
  "Ethnicities.White Alone",
  "Ethnicities.White Alone, not Hispanic or Latino",
  "Income.Persons Below Poverty Level",
]

# Functions

def processor(line):
  return [part.strip() for part in line.strip().split(":")]

def check_field(field):
  if field not in valid_fields:
    raise ValueError(f"{field} is not a valid field!")

current_list = [county.county for county in data]

def display():
  print(current_list)

def filter_state(state) -> None:
  global current_list
  current_list = [d.county for d in data if d.state == state]
  display()
  print(f"Filter: state == {state} ({len(current_list)} entries)")

def filter_gt(field, threshold):
  global current_list
  key, value = field.split(".")
  current_list = [d.county for d in data if getattr(d, key.lower())[value] > float(threshold)]
  print(f"Filter: {field} gt {threshold} ({len(current_list)} entries)")

def filter_lt(field, threshold):
  global current_list
  key, value = field.split(".")
  current_list = [d.county for d in data if getattr(d, key.lower())[value] < float(threshold)]
  print(f"Filter: {field} lt {threshold} ({len(current_list)} entries)")

def population_total():
  global current_list
  count = 0
  for d in data:
    if d.county in current_list:
      count += d.population['2014 Population']
  print(f"2014 population: {count}")
  return count

def population_field(field):
  global current_list
  key, value = field.split(".")
  count = 0
  for d in data:
    if d.county in current_list and value in getattr(d, key.lower()):
      count += getattr(d, key.lower())[value] * d.population['2014 Population'] / 100
  print(f"2014 {field} population: {count}")
  return count

def percent_field(field):
  global current_list
  key, value = field.split(".")
  count = 0
  total = 0
  for d in data:
    if d.county in current_list and value in getattr(d, key.lower()):
      count += getattr(d, key.lower())[value] * d.population['2014 Population'] / 100
      total += d.population['2014 Population']
  print(f"2014 {field} percentage: {count / total * 100}")
  return count / total * 100


# Run ops

if len(sys.argv) < 2:
  raise FileNotFoundError("Missing files to check!")
with open(sys.argv[1], 'r') as f:
  for lines, line in enumerate(f, start=1):
    parts = processor(line)
    if not parts:
      continue
    operator = parts[0]

    if operator == 'filter-state':

      if len(parts) != 2:
        raise ValueError("Invalid number of arguments!")
      if not parts[1]:
        raise ValueError("No state found!")

      filter_state(parts[1])

    elif operator in ['filter-gt', 'filter-lt']:

      ## funtion0 field1 threshold2
      if len(parts) != 3:
        raise ValueError("Invalid number of arguments!")     
      check_field(parts[1])
      if not parts[1] or not parts[2]:
        raise ValueError("No threshold found!")
      threshold = float(parts[2])
      if threshold < 0:
        raise ValueError("Threshold can't be negative")

      if operator == 'filter-gt':
        filter_gt(parts[1], parts[2])
      else:
        filter_lt(parts[1], parts[2])

    elif operator == 'population-total':
      if len(parts) != 1:
        raise ValueError("No arguments required")
      population_total()

    elif operator == 'population':
      if len(parts) != 2:
        raise ValueError("2 arguments required!")
      check_field(parts[1])
      population_field(parts[1])

    elif operator == 'percent':
      if len(parts) != 2:
        raise ValueError("2 arguments required!")
      check_field(parts[1])
      percent_field(parts[1])

    else:
      raise ValueError("Operation not found!")