import os
import shutil
import datetime
import schedule
import time

source_directory = r"C:\Users\Shiel Dy_2\Pictures\LifeFrame"
destination_directory = r"C:\Users\Shiel Dy_2\Desktop\New folder"

def copy_folder_to_directory(source, destination):
    today = datetime.date.today()
    destination_dir = os.path.join(destination, str(today))

    try:
        shutil.copytree(source, destination_dir)
        print(f"Folder copied successfully to {destination_dir}")

    except FileExistsError:
        print(f"The folder for today already exists at {destination_dir}.")

schedule.every().day.at("09:00").do(lambda: copy_folder_to_directory(source_directory, destination_directory)) # Schedule the task to run daily at 9:00 AM

while True:
    schedule.run_pending() # Run scheduled tasks
    time.sleep(60)  # Check every minute