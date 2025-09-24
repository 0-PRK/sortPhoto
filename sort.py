# sort.py (Version 7 - Final with RAW Support)
import os
import shutil
import argparse
from datetime import datetime
import exifread
import logging
from tinytag import TinyTag

# Configure logging to ignore all warnings
logging.basicConfig(level=logging.ERROR)

def parse_flexible_date(date_str):
    """Tries to parse a date string from a few common formats."""
    common_formats = [
        '%Y-%m-%dT%H:%M:%S.%fZ', # Format with milliseconds
        '%Y-%m-%dT%H:%M:%S',     # Format without milliseconds
        '%Y-%m-%d %H:%M:%S'       # Another common format
    ]
    for fmt in common_formats:
        try:
            return datetime.strptime(date_str, fmt)
        except (ValueError, TypeError):
            continue
    return None

def get_media_creation_date(file_path):
    """Determines the creation date for any media file."""
    creation_date = None
    
    try:
        tag = TinyTag.get(file_path)
        if 'creation_time' in tag.other:
            date_str = tag.other['creation_time']
            creation_date = parse_flexible_date(date_str)
    except Exception:
        pass

    # For photos, including RAW, exifread is best
    if not creation_date and file_path.lower().endswith(('.jpg', '.jpeg', '.heic', '.arw', '.cr2', '.nef')):
        try:
            with open(file_path, 'rb') as f:
                tags = exifread.process_file(f, stop_tag="EXIF DateTimeOriginal", details=False)
                if "EXIF DateTimeOriginal" in tags:
                    date_str = str(tags["EXIF DateTimeOriginal"])
                    creation_date = datetime.strptime(date_str, '%Y:%m:%d %H:%M:%S')
        except Exception:
            pass

    if not creation_date:
        try:
            mod_time = os.path.getmtime(file_path)
            creation_date = datetime.fromtimestamp(mod_time)
        except Exception:
            return None
            
    return creation_date

def main():
    parser = argparse.ArgumentParser(description="A robust script to organize photos and videos into folders by year and month.")
    parser.add_argument('source_dir', type=str, help='The folder with your unorganized media.')
    parser.add_argument('dest_dir', type=str, help='The folder where media will be organized.')
    parser.add_argument('--copy', action='store_true', help='Copy files instead of moving them (safer).')
    parser.add_argument('--test', action='store_true', help='Run in test mode (simulation) without moving or copying files.')
    
    args = parser.parse_args()
    
# Added all remaining media, including audio formats
    allowed_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.heic', 
                          '.mov', '.mp4', '.avi', '.mkv',
                          '.arw', '.cr2', '.nef',
                          '.dng', '.mp', '.mv',
                          '.mp3', '.m4a', '.mp~2') # Added audio formats

    if not os.path.exists(args.dest_dir):
        os.makedirs(args.dest_dir)
        print(f"Created destination directory: {args.dest_dir}")

    for root, _, files in os.walk(args.source_dir):
        for filename in files:
            # Also process files starting with an underscore
            if filename.startswith('.') or not filename.lower().endswith(allowed_extensions):
                continue
            
            source_path = os.path.join(root, filename)
            creation_date = get_media_creation_date(source_path)
            
            if not creation_date:
                print(f"⚠️  Could not determine date for: {filename}. Skipping.")
                continue
            
            year_folder = os.path.join(args.dest_dir, str(creation_date.year))
            month_folder = os.path.join(year_folder, creation_date.strftime('%m-%B'))
            destination_path = os.path.join(month_folder, filename)
            
            print(f"Processing: {filename} -> {destination_path}")
            
            if args.test:
                continue

            if not os.path.exists(month_folder):
                os.makedirs(month_folder)

            counter = 1
            base, ext = os.path.splitext(destination_path)
            while os.path.exists(destination_path):
                destination_path = f"{base}_{counter}{ext}"
                counter += 1

            try:
                if args.copy:
                    shutil.copy2(source_path, destination_path)
                else:
                    shutil.move(source_path, destination_path)
            except Exception as e:
                print(f"❌ Error processing {filename}: {e}")

    print("\n✅ Sorting complete.")
    if args.test:
        print("Test mode finished. No files were changed.")

if __name__ == '__main__':
    main()