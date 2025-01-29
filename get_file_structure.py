import os

def write_directory_structure(root_dir, ignore_dirs, output_file):
    """
    Creates a txt file with the directory structure and file names.

    Parameters:
    - root_dir (str): The directory to start scanning.
    - ignore_dirs (list): List of subdirectories to ignore (by name, not path).
    - output_file (str): The name of the output text file.
    """
    with open(output_file, "w") as f:
        for root, dirs, files in os.walk(root_dir):
            # Update 'dirs' to exclude ignored directories
            dirs[:] = [d for d in dirs if d not in ignore_dirs]
            
            # Write the current directory
            level = root.replace(root_dir, "").count(os.sep)
            indent = "    " * level
            f.write(f"{indent}[{os.path.basename(root)}]\n")
            print(f"Processing directory: {root}")
            
            # Write file names
            sub_indent = "    " * (level + 1)
            for file in files:
                f.write(f"{sub_indent}{file}\n")

    print(f"\nDirectory structure saved to '{output_file}'")

if __name__ == "__main__":
    # Static inputs: Define the directory and ignore list here
    root_directory = r"C:\Users\hahna\UA_Classes\000_Capstone\mentor-management-system"  # Replace with the target directory
    ignored_directories = ["node_modules", ".git", "__pycache__"]  # Add directories to ignore
    output_filename = "file_structure.txt"

    # Generate the file
    write_directory_structure(root_directory, ignored_directories, output_filename)
