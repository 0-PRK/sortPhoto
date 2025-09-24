# clean_junk.py
import os
import argparse

def clean_junk_files(target_dir, test_mode=True):
    """Scans a directory and deletes specified junk files."""
    
    # List of file extensions to delete (case-insensitive)
    junk_extensions = ['.json', '.db', '.thm', '.tmp', '.uuid', '.mp~2']
    
    files_to_delete = []

    print(f"Scanning for junk files in: {target_dir}\n")

    for root, _, files in os.walk(target_dir):
        for filename in files:
            _, ext = os.path.splitext(filename)
            if ext.lower() in junk_extensions:
                full_path = os.path.join(root, filename)
                files_to_delete.append(full_path)

    if not files_to_delete:
        print("✅ No junk files found to delete.")
        return

    print(f"Found {len(files_to_delete)} junk files to remove.")
    
    if test_mode:
        print("\n--- TEST MODE ---")
        print("The following files would be deleted (showing first 20):")
        for f in files_to_delete[:20]:
            print(f"  - {f}")
        print("\nRun without the --test flag to delete these files.")
        return
        
    print("\n--- DELETING FILES ---")
    deleted_count = 0
    for f in files_to_delete:
        try:
            os.remove(f)
            deleted_count += 1
            print(f"Deleted: {f}")
        except Exception as e:
            print(f"❌ Error deleting {f}: {e}")
            
    print(f"\n✅ Cleanup complete. Deleted {deleted_count} files.")

def main():
    parser = argparse.ArgumentParser(description="Deletes junk files (.json, .thm, etc.) from a directory.")
    parser.add_argument('target_dir', type=str, help='The folder you want to clean.')
    parser.add_argument('--test', action='store_true', help='Run in test mode to see which files would be deleted.')
    args = parser.parse_args()
    
    if not args.test:
        confirm = input(f"WARNING: You are about to permanently delete all junk files from '{args.target_dir}'.\nAre you sure you want to continue? (y/n): ")
        if confirm.lower() != 'y':
            print("Operation cancelled.")
            return

    clean_junk_files(args.target_dir, args.test)

if __name__ == '__main__':
    main()