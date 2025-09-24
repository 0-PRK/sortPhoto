# find_duplicates.py
import os
import hashlib
import argparse
from collections import defaultdict

def hash_file(path, blocksize=65536):
    """Calculates the SHA256 hash of a file."""
    hasher = hashlib.sha256()
    try:
        with open(path, 'rb') as f:
            buf = f.read(blocksize)
            while len(buf) > 0:
                hasher.update(buf)
                buf = f.read(blocksize)
        return hasher.hexdigest()
    except IOError:
        return None

def find_duplicates(target_dir):
    """Finds and lists duplicate files in a directory."""
    print(f"Scanning for duplicates in: {target_dir}\n")
    
    file_hashes = defaultdict(list)
    
    # --- Step 1: Scan all files and group by hash ---
    for root, _, files in os.walk(target_dir):
        print(f"Scanning folder: {root}")
        for filename in files:
            if filename.startswith('.'):
                continue
            
            full_path = os.path.join(root, filename)
            file_hash = hash_file(full_path)
            
            if file_hash:
                file_hashes[file_hash].append(full_path)

    # --- Step 2: Report the duplicates ---
    duplicate_sets = {key: paths for key, paths in file_hashes.items() if len(paths) > 1}
    
    if not duplicate_sets:
        print("\n✅ No duplicate files found.")
        return {}

    print("\n--- Duplicate Files Found ---")
    for i, (file_hash, paths) in enumerate(duplicate_sets.items(), 1):
        print(f"\nSet {i} (Hash: {file_hash[:10]}...):")
        # The first file is considered the original, the rest are duplicates
        print(f"  - Original: {paths[0]}")
        for dup_path in paths[1:]:
            print(f"  - DUPLICATE: {dup_path}")
            
    return duplicate_sets

def delete_duplicates(duplicate_sets):
    """Deletes the duplicate files, keeping one copy of each."""
    if not duplicate_sets:
        print("No duplicates to delete.")
        return
        
    print("\n--- DELETING DUPLICATES ---")
    total_deleted = 0
    for paths in duplicate_sets.values():
        # Keep the first file (paths[0]), delete the rest (paths[1:])
        for file_to_delete in paths[1:]:
            try:
                os.remove(file_to_delete)
                print(f"Deleted: {file_to_delete}")
                total_deleted += 1
            except Exception as e:
                print(f"❌ Error deleting {file_to_delete}: {e}")
                
    print(f"\n✅ Deletion complete. Removed {total_deleted} duplicate files.")

def main():
    parser = argparse.ArgumentParser(description="Finds and optionally deletes duplicate files in a directory based on content.")
    parser.add_argument('target_dir', type=str, help='The folder to scan for duplicates.')
    parser.add_argument('--delete', action='store_true', help='Permanently delete the found duplicates, keeping one copy of each.')
    
    args = parser.parse_args()

    if not os.path.isdir(args.target_dir):
        print(f"❌ Error: The directory '{args.target_dir}' does not exist.")
        return
        
    duplicates = find_duplicates(args.target_dir)
    
    if args.delete and duplicates:
        confirm = input(f"\nWARNING: You are about to permanently delete {sum(len(v)-1 for v in duplicates.values())} duplicate files.\nThis cannot be undone. Are you sure? (y/n): ")
        if confirm.lower() == 'y':
            delete_duplicates(duplicates)
        else:
            print("Operation cancelled.")

if __name__ == '__main__':
    main()