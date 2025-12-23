import os
import shutil
import argparse


def copy_and_sort_files(source_dir: str, destination_dir: str) -> None:
    """
    Recursively copies files from source_dir to destination_dir,
    sorting them into subdirectories by file extension.
    """
    try:
        for item in os.listdir(source_dir):
            src_path: str = os.path.join(source_dir, item)
            if os.path.isdir(src_path):
                copy_and_sort_files(src_path, destination_dir)
            elif os.path.isfile(src_path):
                ext: str = os.path.splitext(item)[1][1:] or 'no_ext'
                ext_dir: str = os.path.join(destination_dir, ext)
                os.makedirs(ext_dir, exist_ok=True)
                dest_path: str = os.path.join(ext_dir, item)
                try:
                    shutil.copy2(src_path, dest_path)
                except Exception as e:
                    print(f"Error copying {src_path}: {e}")
    except Exception as e:
        print(f"Error accessing {source_dir}: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Copy and sort files by extension.")
    parser.add_argument("source_dir", help="Path to the source directory")
    parser.add_argument(
        "destination_dir",
        nargs="?",
        default="dist",
        help="Path to the destination directory (default: dist)")
    args = parser.parse_args()

    copy_and_sort_files(args.source_dir, args.destination_dir)
    print("Copying and sorting completed.")
