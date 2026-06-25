import shutil

def create_zip(project_folder):

    shutil.make_archive(
        base_name=project_folder,
        format="zip",
        root_dir=project_folder
    )

    return f"{project_folder}.zip"