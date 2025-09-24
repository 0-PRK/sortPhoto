# rename_month_folders.py
import os
import argparse

def rename_month_folders(organized_photos_dir, test_mode=True):
    """Renames month folders from 'January' format to '01-January' format."""
    
    # Mapping of month names to numbers
    month_mapping = {
        'January': '01-January',
        'February': '02-February', 
        'March': '03-March',
        'April': '04-April',
        'May': '05-May',
        'June': '06-June',
        'July': '07-July',
        'August': '08-August',
        'September': '09-September',
        'October': '10-October',
        'November': '11-November',
        'December': '12-December'
    }
    
    folders_to_rename = []
    
    print(f"Scanning for month folders to rename in: {organized_photos_dir}\n")
    
    # Walk through year folders
    for item in os.listdir(organized_photos_dir):
        year_path = os.path.join(organized_photos_dir, item)
        
        # Skip if not a directory or doesn't look like a year
        if not os.path.isdir(year_path) or not item.isdigit():
            continue
            
        print(f"Checking year folder: {item}")
        
        # Check month folders within this year
        for month_item in os.listdir(year_path):
            month_path = os.path.join(year_path, month_item)
            
            # Skip if not a directory
            if not os.path.isdir(month_path):
                continue
                
            # Check if this is an old-format month folder that needs renaming
            if month_item in month_mapping:
                old_path = month_path
                new_name = month_mapping[month_item]
                new_path = os.path.join(year_path, new_name)
                
                folders_to_rename.append((old_path, new_path, f"{item}/{month_item} -> {item}/{new_name}"))
                print(f"  Found: {month_item} -> will rename to {new_name}")
            elif month_item.startswith(('01-', '02-', '03-', '04-', '05-', '06-', '07-', '08-', '09-', '10-', '11-', '12-')):
                print(f"  Already renamed: {month_item}")
            else:
                print(f"  Unknown folder: {month_item} (skipping)")
    
    if not folders_to_rename:
        print("\n✅ No month folders need renaming.")
        return
        
    print(f"\nFound {len(folders_to_rename)} month folders to rename:")
    for _, _, display_name in folders_to_rename:
        print(f"  - {display_name}")
    
    if test_mode:
        print("\n--- TEST MODE ---")
        print("Run without --test flag to perform the actual renaming.")
        return
        
    print("\n--- RENAMING FOLDERS ---")
    renamed_count = 0
    
    for old_path, new_path, display_name in folders_to_rename:
        try:
            if os.path.exists(new_path):
                print(f"❌ Cannot rename {display_name}: destination already exists")
                continue
                
            os.rename(old_path, new_path)
            print(f"✅ Renamed: {display_name}")
            renamed_count += 1
            
        except Exception as e:
            print(f"❌ Error renaming {display_name}: {e}")
    
    print(f"\n✅ Renaming complete. Successfully renamed {renamed_count} folders.")

def main():
    parser = argparse.ArgumentParser(description="Renames month folders from 'January' to '01-January' format for proper chronological sorting.")
    parser.add_argument('organized_photos_dir', type=str, help='The root folder containing your organized photos (with year/month structure).')
    parser.add_argument('--test', action='store_true', help='Run in test mode to see what would be renamed without making changes.')
    
    args = parser.parse_args()
    
    if not os.path.isdir(args.organized_photos_dir):
        print(f"❌ Error: The directory '{args.organized_photos_dir}' does not exist.")
        return
    
    if not args.test:
        confirm = input(f"WARNING: You are about to rename month folders in '{args.organized_photos_dir}'.\nThis will change folder names from 'January' to '01-January' format.\nAre you sure you want to continue? (y/n): ")
        if confirm.lower() != 'y':
            print("Operation cancelled.")
            return
    
    rename_month_folders(args.organized_photos_dir, args.test)

if __name__ == '__main__':
    main()