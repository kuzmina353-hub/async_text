import os
import asyncio
import tkinter as tk
from tkinter import filedialog, messagebox
import aiofiles

async def search_in_file(file_path, search_text, result_list):
    try:
        async with aiofiles.open(file_path, 'r', encoding='utf-8') as file:
            content = await file.read()
        if search_text.lower() in content.lower():
            result_list.append(file_path)
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")



async def search_in_dir(directory_path, search_text, result_list):
    tasks = []
    for root, dirs, files in os.walk(directory_path):
        for file in files:
            if file.endswith(".txt"):
                file_path = os.path.join(root, file)
                tasks.append(search_in_file(file_path, search_text, result_list))
    await asyncio.gather(*tasks)


def save_results(results):
    with open("search_results.txt", 'w', encoding='utf-8') as f:
        for result in results:
            f.write(result + '\n')


def start_search():
    search_text = text_field.get("1.0", "end-1c").strip()
    if not search_text:
        messagebox.showwarning("Incoming Data", "Enter the text fragment to search for.")
        return

    directory_path = dir_label["text"]
    if not directory_path:
        messagebox.showwarning("Choose Directory", "Choose a directory.")
        return

    result_list = []

    asyncio.run(search_in_dir(directory_path, search_text, result_list))

    if result_list:
        messagebox.showinfo("Search Results", f"The fragment was found in {len(result_list)}")
        save_results(result_list)
    else:
        messagebox.showinfo("Search Results", "The fragment was not found.")

def choose_directory():
    directory_path = filedialog.askdirectory()
    if directory_path:
        dir_label.config(text=directory_path)


root = tk.Tk()
root.title("Search text in docs")

text_field = tk.Text(root, height=5, width=40)
text_field.pack(pady=10)

choose_dir_button = tk.Button(root, text="Choose Directory", command=choose_directory)
choose_dir_button.pack(pady=5)

dir_label = tk.Label(root, text="", fg="blue")
dir_label.pack(pady=5)

search_button = tk.Button(root, text="Start Searching", command=start_search)
search_button.pack(pady=10)

root.mainloop()

