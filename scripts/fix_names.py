import os
import uuid

def super_rename(dataset_path):
    # The \\?\ prefix allows Windows to handle paths longer than 260 characters
    # We must use absolute paths for this to work perfectly
    abs_path = os.path.abspath(dataset_path)
    win_prefix = "\\\\?\\" 
    
    print(f"Starting deep rename in: {abs_path}")

    for root, dirs, files in os.walk(abs_path):
        for i, filename in enumerate(files):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                # 1. Setup paths with the long-path prefix
                old_file_path = win_prefix + os.path.join(root, filename)
                
                # 2. Generate a unique temp name to avoid "File Exists" error
                extension = os.path.splitext(filename)[1]
                folder_name = os.path.basename(root)
                unique_id = uuid.uuid4().hex[:6] # unique 6 chars
                
                new_short_name = f"{folder_name}_{i}_{unique_id}{extension}"
                new_file_path = win_prefix + os.path.join(root, new_short_name)
                
                try:
                    os.rename(old_file_path, new_file_path)
                except Exception as e:
                    print(f"Could not rename {filename[:30]}... Error: {e}")

    print("\n✅ Cleanup Complete! All long filenames have been shortened.")

# IMPORTANT: Ensure this matches your folder structure exactly
path_to_clean = "F:/project/Animal_Classification_Project/dataset/processed"
super_rename(path_to_clean)