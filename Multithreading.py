import threading
import time
import csv
from datetime import datetime
from mpu6050 import mpu6050
from rplidar import RPLidar

import math
from datetime import datetime

# Initialize the MPU6050 sensor
mpu = mpu6050(0x68)

# Initialize the RPLidar scanner
lidar = RPLidar('/dev/ttyUSB0')  # Update the port if necessary

# Set the duration for data collection in seconds
duration = 10  # Example: Collect data for 10 seconds

# Function to convert timestamp string to seconds
def timestamp_to_seconds(timestamp_str):
    # Strip leading and trailing spaces from the timestamp string
    timestamp_str = timestamp_str.strip()
    # Parse the timestamp string with microseconds
    time_obj = datetime.strptime(timestamp_str, "%H:%M:%S.%f")
    # Convert the time to total seconds
    total_seconds = time_obj.hour * 3600 + time_obj.minute * 60 + time_obj.second + time_obj.microsecond / 1e6
    return total_seconds


# Function to read data from MPU6050 sensor
def read_mpu6050():
    desktop_folder = "/home/pokharelg1/Desktop/"
    data_file = desktop_folder + "mpu6050_data.csv"
    
    # Open CSV file for writing MPU6050 data
    with open(data_file, 'w', newline='') as csvfile:
        fieldnames = ['Timestamp', 'Temperature', 'Acc_X', 'Acc_Y', 'Acc_Z', 'Gyro_X', 'Gyro_Y', 'Gyro_Z']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        start_time = time.time()
        while (time.time() - start_time) < duration:
            current_time = datetime.now().strftime(' %H:%M:%S.%f')[:-3]  # Include microseconds
            temp = mpu.get_temp()
            accel_data = mpu.get_accel_data()
            gyro_data = mpu.get_gyro_data()

            writer.writerow({
                'Timestamp': current_time,
                'Temperature': temp,
                'Acc_X': accel_data['x'],
                'Acc_Y': accel_data['y'],
                'Acc_Z': accel_data['z'],
                'Gyro_X': gyro_data['x'],
                'Gyro_Y': gyro_data['y'],
                'Gyro_Z': gyro_data['z']
            })

            time.sleep(0.01)  # Adjust sleep time as needed


# Function to read data from RPLidar sensor
def read_rplidar():
    desktop_folder = "/home/pokharelg1/Desktop/"
    data_file = desktop_folder + "lidar_data.csv"
    
    # Open the data file for writing
    with open(data_file, 'w') as file:
        file.write("Timestamp, Timestamp_number, Quality, Angle, Distance, X, Y\n")  # Headers
        
        start_time = time.time()
        
        # Collect data for the specified duration
        for scan in lidar.iter_measurments():
            timestamp = datetime.now()  # Update timestamp for each scan
            _, quality, angle, distance = scan
            x = (distance * math.cos((angle * (math.pi / 180)))) / 10
            y = (distance * math.sin((angle * (math.pi / 180)))) / 10

            time_str = timestamp.strftime(" %H:%M:%S.%f")[:-3]  # Include microseconds
            timestamp_number = timestamp_to_seconds(time_str)
            regular_timestamp = timestamp.strftime("%H:%M:%S.%f")[:-3]  # Include microseconds

            file.write(f"{regular_timestamp}, {timestamp_number}, {quality}, {angle}, {distance}, {x}, {y}\n")

            if (time.time() - start_time) >= duration:
                break


# Start threads for both sensor readings
thread_mpu6050 = threading.Thread(target=read_mpu6050)
thread_rplidar = threading.Thread(target=read_rplidar)

# Start the threads
thread_mpu6050.start()
thread_rplidar.start()

# Wait for threads to finish (shouldn't happen in this case)
thread_mpu6050.join()
thread_rplidar.join()

# Close the lidar connection
lidar.stop_motor()
lidar.disconnect()
