import os
import shutil
import sys

from generate_page import generate_pages_recursive


def copy_files_recursive(source_dir, dest_dir):
    if not os.path.exists(dest_dir):
        os.mkdir(dest_dir)

    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        dest_path = os.path.join(dest_dir, filename)

        print(f"Copying: {source_path} -> {dest_path}")

        if os.path.isfile(source_path):
            shutil.copy(source_path, dest_path)
        else:
            copy_files_recursive(source_path, dest_path)


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    source_dir = "./static"
    dest_dir = "./docs"

    if not os.path.isdir(source_dir):
        raise ValueError("Static directory does not exist")

    print("Deleting docs directory...")

    if os.path.exists(dest_dir):
        shutil.rmtree(dest_dir)

    print("Copying static files...")
    copy_files_recursive(source_dir, dest_dir)

    print("Generating website...")

    generate_pages_recursive(
        "./content",
        "./template.html",
        "./docs",
        basepath,
    )

    print("Website generated successfully!")


if __name__ == "__main__":
    main()