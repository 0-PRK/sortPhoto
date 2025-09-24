# scan_leftovers.py
import os
import argparse
from collections import defaultdict

def scan_folder(source_dir):
    """Scans a directory and reports all files grouped by extension."""
    
    file_extensions = defaultdict(list)
    file_count = 0

    print(f"Scanning directory: {source_dir}\n")

    # Walk through all directories and subdirectories
    for root, _, files in os.walk(source_dir):
        for filename in files:
            # Skip hidden system files like .DS_Store on macOS
            if filename.startswith('.'):
                continue
            
            file_count += 1
            
            # Get the file extension
            # os.path.splitext splits 'photo.JPG' into ('photo', '.JPG')
            _, ext = os.path.splitext(filename)
            
            # If there's no extension, group it as 'No Extension'
            if not ext:
                ext = "No Extension"
                
            file_extensions[ext.lower()].append(filename)

    # --- Reporting ---
    if file_count == 0:
        print("✅ The folder is empty. No files found.")
        return

    print(f"Scan complete. Found {file_count} total files with {len(file_extensions)} unique extension(s).\n")
    print("--- File Type Summary ---")

    # Sort extensions for a clean report
    for ext in sorted(file_extensions.keys()):
        count = len(file_extensions[ext])
        print(f"Extension: {ext:<15} | Files Found: {count}")

    print("\n--- Detailed File List (First 5 of each type) ---")
    for ext in sorted(file_extensions.keys()):
        count = len(file_extensions[ext])
        sample_files = file_extensions[ext][:5] # Show up to 5 examples
        print(f"\nExtension: {ext} ({count} files)")
        for f in sample_files:
            print(f"  - {f}")


def main():
    parser = argparse.ArgumentParser(description="Scans a directory to find and list all remaining files by extension.")
    parser.add_argument('source_dir', type=str, help='The folder you want to scan.')
    args = parser.parse_args()

    if not os.path.isdir(args.source_dir):
        print(f"❌ Error: The directory '{args.source_dir}' does not exist.")
        return
        
    scan_folder(args.source_dir)

if __name__ == '__main__':
    main()