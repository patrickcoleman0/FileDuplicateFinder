import argparse
from .core import find_duplicates

def main():
    parser = argparse.ArgumentParser(description="Find duplicate files by content")
    parser.add_argument("path", help="Path to scan")
    parser.add_argument("--algo", default="sha256", choices=["md5","sha1","sha256"], help="Hash algorithm")
    parser.add_argument("--hidden", action="store_true", help="Include hidden files")
    args = parser.parse_args()

    groups = find_duplicates(args.path, algo=args.algo, include_hidden=args.hidden)
    dup_count = 0
    for h, files in groups.items():
        if len(files) > 1:
            dup_count += len(files)
            print(f"== {h} ==")
            for f in files:
                print(f"  {f}")
    if dup_count == 0:
        print("No duplicates found.")
        return 1
    return 0
