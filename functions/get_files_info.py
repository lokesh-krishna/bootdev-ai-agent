import os


def get_files_info(working_directory, directory="."):
    absolute_working_directory = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_working_directory, directory))

    if not os.path.isdir(directory):
        return f"Error: '{directory}' is not a directory"
    if (
        os.path.commonpath([absolute_working_directory, target_dir])
        != working_directory
    ):
        return f"Error: Cannot list '{directory}' as it is outside the permitted working directory"
    else:
        path_contents = os.listdir(target_dir)
        item_list = []
        for element in path_contents:
            item_list.append(
                f"{element}: file_size={os.path.getsize(element)}, is_dir={os.path.isdir(element)}"
            )
        print(f"Result for {directory} directory:")
        for item in item_list:
            print(f"{item}")
