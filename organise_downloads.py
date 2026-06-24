import os
from pathlib import Path
from shutil import move
import time
from datetime import datetime

# --- Define your Downloads folder path ---
downloads = Path.home() / "Downloads"  # Works on Windows, Linux, Mac

# making the directories
root_dir = "C:\\Users\\Desire\\Downloads"
image_dir = "C:\\Users\\Desire\\Downloads\\images"
documents_dir = "C:\\Users\\Desire\\Downloads\\documents"
videos_dir = "C:\\Users\\Desire\\Downloads\\videos"
programs_dir = "C:\\Users\\Desire\\Downloads\\programs"
archives_dir = "C:\\Users\\Desire\\Downloads\\archives"
code_dir = "C:\\Users\\Desire\\Downloads\\code"
music_dir = "C:\\Users\\Desire\\Downloads\\music"

# --- Map file extensions to folder names ---
FILE_CATEGORIES = {
    "Images":     [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp", ".drawio"],
    "Videos":     [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "Music":      [".mp3", ".wav", ".flac", ".aac", ".ogg",".amr"],
    "Documents":  [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv","ppt"],
    "Programs":   [".exe", ".msi", ".dmg", ".deb", ".apk",".pth"],
    "Archives":   [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Code":       [".py", ".js", ".html", ".css", ".java", ".cpp", ".json"],
}

def get_category(extension):
    """Return the folder name for a given file extension."""
    for category, extensions in FILE_CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Others"  # Default folder for unknown types

def organise_downloads():
    """Organize files in Downloads folder by category."""
    moved = 0
    skipped = 0

    # Get list of files in root directory
    files = []
    for f in os.listdir(root_dir):
        file_path = os.path.join(root_dir, f)
        if os.path.isfile(file_path) and not f.startswith('.') and f != os.path.basename(__file__):
            files.append(f)

    # Move files to respective folders based on extension
    for file in files:
        file_path = os.path.join(root_dir, file)
        
        # Get file extension
        _, extension = os.path.splitext(file)
        
        # Get category for this extension
        category = get_category(extension)
        
        # Create appropriate target directory
        target_dir_map = {
            "Images": image_dir,
            "Documents": documents_dir,
            "Videos": videos_dir,
            "Programs": programs_dir,
            "Archives": archives_dir,
            "Music": music_dir,
            "Code": code_dir,
        }
        
        target_dir = target_dir_map.get(category, os.path.join(root_dir, "Others"))
        
        # Create the category folder if it doesn't exist
        os.makedirs(target_dir, exist_ok=True)
        
        target_path = os.path.join(target_dir, file)
        
        # Avoid overwriting files with the same name
        if os.path.exists(target_path):
            print(f"Skipped (already exists): {file}")
            skipped += 1
            continue
        
        try:
            move(file_path, target_path)
            print(f"Moved: {file} → {category}/")
            moved += 1
        except Exception as e:
            print(f"Error moving {file}: {e}")
            skipped += 1

    print(f"\nDone! {moved} file(s) moved, {skipped} skipped.")

# --- Scheduler using threading (no external dependencies) ---
def scheduler(hour=11, minute=0):
    """Run the organise_downloads task daily at specified time"""
    print(f"Scheduler started! Will organize downloads daily at {hour:02d}:{minute:02d}")
    while True:
        try:
            now = datetime.now()
            scheduled_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
            
            # If scheduled time has passed today, calculate for tomorrow
            if now > scheduled_time:
                scheduled_time = scheduled_time.replace(day=scheduled_time.day + 1)
            
            # Calculate sleep time
            sleep_seconds = (scheduled_time - now).total_seconds()
            
            print(f"Next run: {scheduled_time.strftime('%Y-%m-%d %H:%M:%S')}")
            time.sleep(sleep_seconds)
            
            # Run the task
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Running automatic organization...")
            organise_downloads()
            
        except KeyboardInterrupt:
            print("\nScheduler stopped by user.")
            break
        except Exception as e:
            print(f"Scheduler error: {e}")
            time.sleep(60)

# --- Main execution ---
if __name__ == "__main__":
    # Run once immediately
    print("Running initial organization...")
    organise_downloads()
    
    # Start the scheduler (runs in main thread)
    print("\nStarting scheduler for automatic daily organization...")
    scheduler()