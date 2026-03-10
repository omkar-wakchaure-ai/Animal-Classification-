import os

DATASET_DIR = "dataset/processed"

def clean_dataset(split):
    split_path = os.path.join(DATASET_DIR, split)

    if not os.path.exists(split_path):
        print(f"Skipping {split} (folder not found)")
        return

    for class_name in os.listdir(split_path):
        class_path = os.path.join(split_path, class_name)

        if not os.path.isdir(class_path):
            continue

        for img in os.listdir(class_path):
            img_path = os.path.join(class_path, img)

            if not os.path.isfile(img_path):
                print("Removing invalid file:", img_path)
                try:
                    os.remove(img_path)
                except:
                    pass

if __name__ == "__main__":
    for split in ["train", "valid", "test"]:
        print(f"Cleaning {split} folder...")
        clean_dataset(split)

    print("✅ Dataset cleanup completed successfully")
