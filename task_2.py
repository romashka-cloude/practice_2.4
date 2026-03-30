import requests
import tkinter as tk
from tkinter import ttk

class RandomAnimal:
    def __init__(self, master):
        self.master = master
        master.title("Случайные коты и собаки")

        self.label = ttk.Label(master, text="Нажмите, чтобы получить рандомную фотографию.")
        self.label.pack(pady=10)

        self.cat_button = ttk.Button(master, text="Получить кота", command=self.get_cat)
        self.cat_button.pack(pady=5)

        self.dog_button = ttk.Button(master, text="Получить собаку", command=self.get_dog)
        self.dog_button.pack(pady=5)

        self.image_label = ttk.Label(master)
        self.image_label.pack(pady=10)

    def get_cat(self):
        response = requests.get("https://api.thecatapi.com/v1/images/search")
        cat_image_url = response.json()[0]['url']
        self.display_image(cat_image_url)

    def get_dog(self):
        response = requests.get("https://dog.ceo/api/breeds/image/random")
        dog_image_url = response.json()['message']
        self.display_image(dog_image_url)

    def display_image(self, image_url):
        response = requests.get(image_url)
        image_path = "resource/temp_image.jpg"
        with open(image_path, "wb") as f:
            f.write(response.content)
        self.image_label.configure(text=f"Изображение сохранено как {image_path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = RandomAnimal(root)
    root.mainloop()
