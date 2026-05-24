import os

# Get current working directory
print("Current Directory:", os.getcwd())

# Create a new folder
os.mkdir("SampleFolder")
print("Folder created successfully")

# List files and folders
print("Files and Folders:")
print(os.listdir())

# Rename folder
os.rename("SampleFolder", "NewFolder")
print("Folder renamed")

# Remove folder
os.rmdir("NewFolder")
print("Folder removed")