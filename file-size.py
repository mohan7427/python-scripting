import os
from heapq import nlargest

def get_directory_size_and_top_files(root_dir, top_n=5):
    total_size = 0
    file_sizes = []

    for dirpath, dirnames, filenames in os.walk(root_dir):
        for f in filenames:
            filepath = os.path.join(dirpath, f)
            try:
                size = os.path.getsize(filepath)
                total_size += size
                file_sizes.append((size, filepath))
            except FileNotFoundError:
                continue  # Handle broken symlinks or removed files

    top_files = nlargest(top_n, file_sizes, key=lambda x: x[0])

    return total_size, top_files

# Example usage:
if __name__ == "__main__":
    directory = input("Enter directory path: ").strip()
    total, top5 = get_directory_size_and_top_files(directory)

    print(f"\nTotal size: {total / (1024**2):.2f} MB")
    print("\nTop 5 largest files:")
    for size, path in top5:
        print(f"{path} - {size / (1024**2):.2f} MB")
