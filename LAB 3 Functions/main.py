# 1: Function for Sum
# Create a function that will add all the numbers in the list


def sum_function():
  num=[2,3,4,5,7,8,5]
  sum=0
  for i in num:
    sum=sum+i
  print("The sum is:",sum)
# sum_function()

# 2: Function for Max
# numbers = [1, 22, 3, 4, 10, 6]
# Create a function to find without using max()

def max_function():
  num=[1, 22, 3, 4, 10, 6]
  max=num[0]
  for i in num:
    if i>max:
      max=i
  print("The maximum number is:",max)
# max_function()

# 3: Average Function
# Create a function to find average
# numbers = [1, 12, 3, 44, 5, 68]
# ● Handle empty list
# ● Return result rounded to 2 decimal places

def average_function():
  num=[1, 12, 3, 44, 5, 68]
  if len(num)==0:
    print("The list is empty")
    return
  sum=0
  for i in num:
    sum=sum+i
  average=sum/len(num)
  print("The average is:",round(average,2))
  
# average_function()

# 4: Count Even Numbers
# numbers = [1, 2, 3, 4, 5, 6]
# Task:
# ● Write a function to count even numbers

def count_even_function():
  num=[1, 2, 3, 4, 5, 6]
  count=0
  for i in num:
    if i%2==0:
      count=count+1
  print("The count of even numbers is:",count)
# count_even_function()

# 5: Full Analysis Program
# data = [12, 15, 20, 25, 30]
# Task:
# Create functions to:
# ● Find mean
# ● Find max
# ● Find min
def full_analysis():
  data=[12, 15, 20, 25, 30]
  
  # Mean
  sum=0
  for i in data:
    sum=sum+i
  mean=sum/len(data)
  
  # Max
  max=data[0]
  for i in data:
    if i>max:
      max=i
  
  # Min
  min=data[0]
  for i in data:
    if i<min:
      min=i
  
  print("Mean:",round(mean,2))
  print("Max:",max)
  print("Min:",min)
  
# full_analysis()

# 6: Data Cleaning
# data = [10, -5, 20, -2, 30]
# Task:
# ● Create a function remove negative numbers
# ● Then calculate average

def data_cleaning():
  data=[10, -5, 20, -2, 30]
  
  # Remove negative numbers
  cleaned_data=[]
  for i in data:
    if i>=0:
      cleaned_data.append(i)
  
  # Calculate average
  if len(cleaned_data)==0:
    print("No positive numbers to calculate average")
    return
  sum=0
  for i in cleaned_data:
    sum=sum+i
  average=sum/len(cleaned_data)
  
  print("Cleaned Data:",cleaned_data)
  print("Average of Cleaned Data:",round(average,2))
  
# data_cleaning()

# 7: Frequency Count
# data = [1, 2, 2, 3, 3, 3]
# Task:
# ● Create a function to count how many times each number appears

def frequency_count():
  data=[1, 2, 2, 3, 3, 3]
  frequency={}
  for i in data:
    if i in frequency:
      frequency[i]=frequency[i]+1
    else:
      frequency[i]=1
  print("Frequency Count:",frequency)
  
# frequency_count()


# 8: User Input Program
# Task:
# ● Ask user to enter 5 numbers
# ● Store in list
# ● Print:
# ○ Mean
# ○ Max
# ○ Min

def user_input_program():
  user_data=[]
  for i in range(5):
    num=int(input(f"Enter number {i+1}: "))
    user_data.append(num)
  
  # Mean
  sum=0
  for i in user_data:
    sum=sum+i
  mean=sum/len(user_data)
  
  # Max
  max=user_data[0]
  for i in user_data:
    if i>max:
      max=i
  
  # Min
  min=user_data[0]
  for i in user_data:
    if i<min:
      min=i
  
  print("Mean:",round(mean,2))
  print("Max:",max)
  print("Min:",min)
  
# user_input_program()



  

