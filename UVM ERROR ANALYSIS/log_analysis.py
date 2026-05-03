import re
import os
import csv  # Import the built-in CSV module

def parse_log_file(log_file_path):
    """
    Parses a single log file for UVM_ERROR and UVM_FATAL counts.
    (This is the fixed version of the parser from 'code2')
    """
    err_count = 0
    fatal_count = 0
    try:
        with open(log_file_path, "r") as fh:
            for each_line in fh:
                # --- BUG FIX ---
                # Added 'each_line' as the second argument to re.search
                # Also added raw string 'r' prefix for safety
                error = re.search(r"UVM_ERROR\s*:\s*(\d+)", each_line)
                fatal = re.search(r"UVM_FATAL\s*:\s*(\d+)", each_line)
                
                if error:
                    err_count = int(error.group(1))
                if fatal:
                    fatal_count = int(fatal.group(1))
            
        if err_count == 0 and fatal_count == 0:
            status = "PASS"
        else:
            status = "FAIL"
            
        print(f"Parsed: {log_file_path}, Error: {err_count}, Fatal: {fatal_count}, Status: {status}")
        return err_count, fatal_count, status
        
    except Exception as e:
        print(f"Error reading {log_file_path}: {e}")
        return 0, 0, "ERROR"

def process_log_directory(log_directory):
    """
    Iterates through a directory, parses all log files, 
    and returns a list of the data.
    """
    data = []
    print(f"--- Processing Log Directory: {log_directory} ---")
    for each_file in os.listdir(log_directory):
        file_path = os.path.join(log_directory, each_file)
        
        # Check if it's a file, not a subdirectory
        if os.path.isfile(file_path):
            err_count, fatal_count, status = parse_log_file(file_path)
            data.append([each_file, err_count, fatal_count, status])
            
    print("--- Directory processing complete ---")
    return data

def generate_csv_report(log_data, csv_file="log_analysis.csv"):
    """
    Takes a list of log data and writes it to a CSV file 
    using the built-in 'csv' module.
    """
    header = ["FILE_NAME", "ERROR_COUNT", "FATAL_COUNT", "STATUS"]
    
    try:
        # 'newline=""' is important to prevent extra blank rows
        with open(csv_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(header)  # Write the header
            writer.writerows(log_data) # Write all the data rows

            # --- Write all the data rows one by one ---
        '''    for row in log_data:
                writer.writerow(row) '''

        print(f"CSV report generated successfully at: {csv_file}")
    
    except Exception as e:
        print(f"Error writing to CSV file: {e}")

# --- Main execution block ---
if __name__ == "__main__":

    # --- IMPORTANT ---
    # You must change this to your actual log directory
    LOG_DIR = "/Users/charankumarreddychintha/Documents/Python_scripting/log_analysis_regression_reports/log"
    
    # Check if the log directory actually exists
    if not os.path.isdir(LOG_DIR):
        print(f"Error: Log directory not found at: {LOG_DIR}")
        print("Please update the LOG_DIR variable in the script.")
    else:
        # 1. Process all logs and get the data
        data_log = process_log_directory(LOG_DIR)
        
        # 2. Write the data to a CSV report
        # We don't call the Excel function, as pandas is removed
        if data_log:
            generate_csv_report(data_log)
        else:
            print("No log files were found or processed.")