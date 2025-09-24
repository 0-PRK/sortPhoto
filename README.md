# SortPhoto - Media Organization Toolkit

A comprehensive Python toolkit for organizing and managing photo and video collections. This project includes four powerful utilities to help you sort, clean, analyze, and deduplicate your media files.

## Features

### 📁 Smart Media Organization (`sort.py`)
- **Automatic date detection** from EXIF data for photos (including RAW formats)
- **Video metadata parsing** for creation dates
- **Flexible date parsing** with multiple format support
- **Year/Month folder structure** for easy navigation
- **Duplicate handling** with automatic renaming
- **Safe operations** with copy mode and test mode
- **Support for multiple formats**:
  - Photos: JPG, JPEG, PNG, GIF, HEIC
  - RAW files: ARW, CR2, NEF, DNG
  - Videos: MOV, MP4, AVI, MKV
  - Audio: MP3, M4A

### 🧹 Junk File Cleanup (`clean_junk.py`)
- **Bulk removal** of unwanted system files
- **Test mode** to preview deletions before execution
- **Configurable extensions** (.json, .db, .thm, .tmp, .uuid, etc.)
- **Safe deletion** with error handling

### 🔍 Directory Analysis (`scan_leftovers.py`)
- **File type analysis** by extension
- **Detailed reporting** with file counts
- **Sample file listing** for each extension type
- **Hidden file filtering** (skips system files)

### 🔄 Duplicate File Detection (`find_duplicates.py`)
- **Content-based duplicate detection** using SHA256 hashing
- **Safe duplicate removal** with confirmation prompts
- **Preserves one copy** of each unique file
- **Detailed reporting** of duplicate sets
- **Cross-directory scanning** for comprehensive analysis

## Installation

1. **Clone this repository**:
   ```bash
   git clone https://github.com/0-PRK/sortPhoto.git
   cd sortPhoto
   ```

2. **Install required dependencies**:
   ```bash
   # Install from requirements file (recommended)
   pip install -r requirements.txt
   
   # Or install manually
   pip install exifread tinytag
   ```

### Optional: Using Virtual Environment

For a clean installation, consider using a virtual environment:

```bash
# Create virtual environment
python -m venv sortphoto-env

# Activate virtual environment
# Windows:
sortphoto-env\Scripts\activate
# macOS/Linux:
source sortphoto-env/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Sort Media Files

Organize your media into year/month folders:

```bash
# Basic usage (moves files)
python sort.py "C:\Unsorted Photos" "C:\Organized Photos"

# Copy files instead of moving (safer)
python sort.py "C:\Unsorted Photos" "C:\Organized Photos" --copy

# Test mode - see what would happen without making changes
python sort.py "C:\Unsorted Photos" "C:\Organized Photos" --test
```

**Example output structure**:
```
Organized Photos/
├── 2023/
│   ├── January/
│   │   ├── IMG_001.jpg
│   │   └── VIDEO_001.mp4
│   └── February/
│       └── IMG_002.jpg
└── 2024/
    └── March/
        └── IMG_003.jpg
```

### Clean Junk Files

Remove unwanted system files from your organized photos:

```bash
# Preview what would be deleted
python clean_junk.py "C:\Organized Photos" --test

# Actually delete the files
python clean_junk.py "C:\Organized Photos"
```

### Scan Directory Contents

Analyze what's left in a directory after sorting:

```bash
python scan_leftovers.py "C:\Unsorted Photos"
```

**Example output**:
```
Extension: .jpg        | Files Found: 1250
Extension: .mp4        | Files Found: 45
Extension: .json       | Files Found: 12
Extension: .thm        | Files Found: 8
```

### Find and Remove Duplicates

Detect and optionally remove duplicate files based on content:

```bash
# Find duplicates without deleting
python find_duplicates.py "C:\Organized Photos"

# Find and delete duplicates (with confirmation)
python find_duplicates.py "C:\Organized Photos" --delete
```

**Example output**:
```
Set 1 (Hash: a1b2c3d4e5...):
  - Original: C:\Photos\2023\January\IMG_001.jpg
  - DUPLICATE: C:\Photos\2023\February\IMG_001_copy.jpg

Set 2 (Hash: f6g7h8i9j0...):
  - Original: C:\Photos\2024\March\VIDEO_001.mp4
  - DUPLICATE: C:\Photos\Backup\VIDEO_001.mp4
```

## Dependencies

- **Python 3.6+**
- **exifread** - For reading EXIF data from photos and RAW files
- **tinytag** - For extracting metadata from video and audio files

Install with:
```bash
pip install exifread tinytag
```

## File Support

| Category | Extensions Supported |
|----------|---------------------|
| **Photos** | .jpg, .jpeg, .png, .gif, .heic |
| **RAW Files** | .arw, .cr2, .nef, .dng |
| **Videos** | .mov, .mp4, .avi, .mkv |
| **Audio** | .mp3, .m4a |
| **Junk Files** | .json, .db, .thm, .tmp, .uuid |

## Safety Features

- **Test mode** available in all scripts
- **Copy mode** for non-destructive sorting
- **Duplicate handling** with automatic renaming
- **Error handling** with detailed logging
- **Confirmation prompts** for destructive operations

## Common Workflows

### 1. Complete Photo Organization Workflow
```bash
# 1. First, test the sorting to see what will happen
python sort.py "C:\Camera Import" "C:\Photos" --test

# 2. Do the actual sorting (copy for safety)
python sort.py "C:\Camera Import" "C:\Photos" --copy

# 3. Find and remove duplicates in organized photos
python find_duplicates.py "C:\Photos" --delete

# 4. Check what's left in the source (copy important files if needed)
python scan_leftovers.py "C:\Camera Import"
# Manually copy any important files that were skipped

# 5. Clean up any junk files from organized photos
python clean_junk.py "C:\Photos" --test
python clean_junk.py "C:\Photos"
```

### 2. Quick Analysis and Cleanup
```bash
# See what's in a directory before processing
python scan_leftovers.py "C:\Messy Photos"

# Find duplicates first
python find_duplicates.py "C:\Messy Photos" --delete

# Clean junk files
python clean_junk.py "C:\Messy Photos" --test
python clean_junk.py "C:\Messy Photos"

# Then organize what remains
python sort.py "C:\Messy Photos" "C:\Clean Photos" --copy
```

### 3. Maintenance Workflow (for existing collections)
```bash
# Regular maintenance of organized photos
python find_duplicates.py "C:\Organized Photos" --delete
python clean_junk.py "C:\Organized Photos"
python scan_leftovers.py "C:\Organized Photos"
```

## Project Structure

```
sortPhoto/
├── sort.py              # Main photo/video organization script
├── clean_junk.py        # System file cleanup utility
├── scan_leftovers.py    # Directory analysis tool
├── find_duplicates.py   # Duplicate file detection and removal
├── README.md           # This documentation
└── .gitignore          # Git ignore rules
```

## Contributing

Contributions are welcome! Please feel free to:

- 🐛 **Report bugs** by opening an issue
- 💡 **Suggest features** or improvements
- 🔧 **Submit pull requests** for bug fixes or new features
- 📚 **Improve documentation**

Before contributing, please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Test your changes thoroughly
4. Commit your changes (`git commit -m 'Add amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## Troubleshooting

### Common Issues

1. **"Could not determine date" warnings**: Some files may not have readable metadata. These files are skipped and you can handle them manually.

2. **Permission errors**: Make sure you have read/write access to both source and destination directories.

3. **Large file operations**: For very large collections, consider using `--copy` mode first, then delete originals after verification.

### Getting Help

- Check that all dependencies are installed: `pip list | grep -E "(exifread|tinytag)"`
- Use `--test` mode to preview operations before executing
- Check file permissions if you encounter access errors

## Version History

- **Version 7** - Added RAW file support and improved date parsing
- Enhanced error handling and logging
- Added audio file support
- Improved duplicate file handling