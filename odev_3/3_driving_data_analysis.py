try: 
    with open("C:/Users/efe-g/Desktop/Surus_Analizi/surus_verisi.csv", "r") as file:
        print(file.read())
except FileNotFoundError:
        print("Error file not found!")


time_list = []
speed_list = []


with open("C:/Users/efe-g/Desktop/Surus_Analizi/surus_verisi.csv", "r") as file:

    title = next(file)

    for row in file:
        data = row.strip().split(",")

        time = data[0]
        time_list.append(time)
        speed = data[1]
        speed_list.append(speed)

        print("Time: ", time)
        print("Speed: ", speed)



def missing_value():
     count = 0
     for i in speed_list:
         if i == "" :
            count += 1 
     return count 

print(f"Missing speed values = {missing_value()}")

def totalMeasurement():
     return len(time_list) - missing_value()

print(f"The total measurement = {totalMeasurement()}")

def average_speed():
     speed = 0.0
     for i in speed_list:
          if i == "":
               continue
          else:
               i = float(i)
               speed = speed + i 
     return speed/totalMeasurement()

print(f"Average speed = {average_speed():.2f}")

for i in speed_list:
     if i == "":
          speed_list.remove(i)

#Deleted the values that were not measured.

speed_list = [float(x) for x in speed_list]

#Converted type of data from string to float in order to make calculations




def max_speed():
     maxspeed = speed_list[0]
     for i in range(len(speed_list)):
          if speed_list[i] > maxspeed:
               maxspeed = speed_list[i]  
     return maxspeed                     

def max_time():
     maxtime = 0
     maxspeed = speed_list[0]
     for i in range(len(speed_list)):
          if speed_list[i] > maxspeed:
               maxspeed = speed_list[i]
               maxtime = i + 1  
     return maxtime                     



def zero_speed():
     count = 0
     for i in range(len(speed_list)):
          if speed_list[i]==0.0:
               count += 1
     return count


def speed_limit():
     count = 0
     for i in range(len(speed_list)):
          if speed_list[i]>30.0:
               count += 1
     return count


def distance():
     travel = 0.0
     for i in range(len(speed_list)):
          travel = travel + speed_list[i]/3.6
     return travel



def main():
     print(f"Max speed = {max_speed()}")
     print(f"The car reached max speed at {max_time()}")
     print(f"The car stopped for {zero_speed()} seconds")
     print(f"The car exceeded the 30 km/h speed limit for {speed_limit()} times")
     print(f"The car traveled {distance():.2f} meters")


main()

f = open("C:/Users/efe-g/Desktop/result.txt" , "w")

f.write("Missing speed values = 2\n")
f.write("The total measurement = 59\n")
f.write("Average speed = 15.72\n")
f.write("Max speed = 34.4\n")
f.write("The car reached max speed at 41\n")
f.write("The car stopped for 15 seconds\n")
f.write("The car exceeded the 30 km/h speed limit for 9 times\n")
f.write("The car traveled 257.69 meters\n")

f.close()