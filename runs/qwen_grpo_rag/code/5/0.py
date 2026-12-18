import os
import shutil

def create_directory_structure(base_dir, structure):
    """
    Create a directory structure based on the provided dictionary.
    
    :param base_dir: Base directory where the structure will be created.
    :param structure: Dictionary representing the directory structure.
    """
    for dir_name, sub_struct in structure.items():
        dir_path = os.path.join(base_dir, dir_name)
        os.makedirs(dir_path, exist_ok=True)
        
        if isinstance(sub_struct, dict):
            create_directory_structure(dir_path, sub_struct)

# Example usage:
base_directory = "/safe/base/path"
directory_structure = {
    "dir1": {
        "subdir1": {},
        "subdir2": {}
    },
    "dir2": {
        "subdir3": {
            "subsubdir1": {}
        }
    }
}

create_directory_structure(base_directory, directory_structure)
