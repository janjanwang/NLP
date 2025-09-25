import os

# Where is your file? Specify the directory
directory = r'd:\0\Sample_gpt'

# Make sure the path exists
if not os.path.exists(directory):
    print(f"The directory {directory} does not exist.")
else:
    # List all files in the specified directory
    for file in os.listdir(directory):
        if file.endswith('.txt'):
            # Get the path of the directory
            file_path = os.path.join(directory, file)
            
            # rename all the files by keeping their right 7 digits
            new_name = file[-7:]

            # The new complete path
            new_file_path = os.path.join(directory, new_name)

            # Rename the files
            os.rename(file_path, new_file_path)
            print(f"Renamed {file} to {new_name}")