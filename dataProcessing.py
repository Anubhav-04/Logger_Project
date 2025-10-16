import pandas as pd
import random
import logging
import string
import numpy as np
import time
import matplotlib.pyplot as plt

def generate_log_entry():
    """
    Generate a random log entry with timestamp, log level, action, user
    """
    timestamp = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
    log_level = random.choices(["INFO", "DEBUG", "ERROR", "WARNING"])
    action = random.choices(["Login", "Logout", "Date Request", "File Upload", "Download", "Error"])
    user = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"{timestamp} - {log_level} - {action} - User: {user}"

# Functions to write logs to a file

def write_logs_to_file(log_filename, num_entries=100):
    """
    Write the specified number of logs in the given file
    """
    try:
        with open(log_filename,'w') as file:
            for _ in range(num_entries):
                log = generate_log_entry()
                if log != "ERROR":
                    file.write(log + '\n')
            print(f"Logs have been successfully written to {log_filename}")
    except Exception as e:
        logging.error(f"Error in write_logs_to_file: {e}")
        print(f"An error occured while writing logs to th file. {e}")
#Function o read log file and process it
def load_and_process_logs(log_filename="generate_logs.txt"):
    """
    Load and process tha data 
    """
    try:
        #Read the log file into a pandas Dataframe, splitting by the ' - ' seperator
        df = pd.read_csv(log_filename, sep=' - ',header=None, names=['Timestamp','Log_level','Actions','User'], engine='python')

        #Clean and trim spaces around the timestamp
        df['Timestamp'] = df["Timestamp"].str.strip()

        #Convert the Timestamp coloumn to datetime
        df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')

        #Drop rows with invalid timestamps
        df = df.dropna(subset=['Timestamp'])

        if df.empty:
            print("No valid data found after timestamp conversion.")
        else:
            print("Data after timestamp conversion:")
            print(df.head())

        df.set_index('Timestamp',inplace=True)

        return df
    except Exception as e:
        print(f"Error processing log file : {e}")

#Function to perform basic statical analysis using Pandas and numpy

def analyze_data(df):
    """
    Performs the basic analysis, such as counting log levels and actions, and computing basic statistics 
    """
    try:
        if df is None or df.empty:
            print("No data available for analysis")
            return None,None
        # Count the occurence of each log level
        log_level_count = df['Log_level'].value_counts()

        # Count the occurence of each Actions
        actions_count = df['Actions'].value_counts()

        log_count = len(df)

        unique_users = df['User'].nunique()
        logs_per_day = df.resample('D').size()

        #Average of actions per day
        average_logs_per_day = logs_per_day.mean()

        #Max logs per day
        max_logs_per_day = logs_per_day.max()

        # #Display summary statistics
        print("\nLog Level Counts\n",log_level_count)
        print("\nActions Counts\n",actions_count)
        print("\nLog Counts\n",log_count)
        print("\nUnique users\n",unique_users)
        print("\nLog per day\n",logs_per_day)
        print("\nAverage Logs per day\n",average_logs_per_day)
        print("\nMaximum Logs per day\n",max_logs_per_day)

        #Create a dictionary to return the analysis results

        stats = {
            "Log Level Counts":log_level_count,
            "Actions Counts":actions_count,
            "Log Counts":log_count,
            "Unique users":unique_users,
            "Log per day":logs_per_day,
            "Average Log per day":average_logs_per_day,
            "Maximum Logs per day":max_logs_per_day
        }

        return stats
    except Exception as e:
        print(f"Error analysing data : {e}")
        return None

# Functions to visulize trends over time using Matplotlib

def visualize_trends(df):
    """
    Visulaze log frequency rends over time using Matplotlib
    """

    try:
        # Resample data to get the number of logs per day
        logs_by_day = df.resample('D').size()

        #Plotting log frequency over time using matplotlib

        plt.figure(figsize=(10,5))
        plt.plot(logs_by_day.index, logs_by_day.values, marker='o', linestyle='-', color='b')

        #Customize the plot
        plt.title('Log Frequency over time')
        plt.xlabel('Date')
        plt.ylabel('Number of logs')
        plt.xticks(rotation=45)
        plt.grid(True)

        #Show the plot
        plt.tight_layout()
        plt.show()

    except Exception as e:
        print(f"Error visulising data : {e}")
log_filename = 'generated_logs.txt'

#Step1: Write random logs to the file
write_logs_to_file(log_filename,num_entries=200)

#Step2: Load and process the logs from the file
df_logs = load_and_process_logs(log_filename)

#Step3: Perform basic analytics on the log Data
if df_logs is not None:
    stats = analyze_data(df_logs)
    

    #Step4: Visualize trends over time
    visualize_trends(df_logs)