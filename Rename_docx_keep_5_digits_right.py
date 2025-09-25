import os

folder_path = "D:/0/Sample_gpt"    # Replace 'path_to_your_folder' with the actual path to your folder

# Function to rename .docx files
def rename_docx_files(folder_path):
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.docx'):
                full_path = os.path.join(root, file)
                name_part = file[:-5]  # Remove the ".docx" part to get the name part
                if len(name_part) > 5:
                    new_name = name_part[-5:] + '.docx'  # Keep the last 6 characters before ".docx"
                else:
                    new_name = file  # If the name part is 6 characters or less, keep it as it is
                new_full_path = os.path.join(root, new_name)
                os.rename(full_path, new_full_path)

# Call the function to rename .docx files in the specified folder and subfolders
rename_docx_files(folder_path)