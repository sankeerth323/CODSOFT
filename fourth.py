import tkinter as tk

movies = {
    "Sholay": "action",
    "Dabangg": "action",
    "War": "action",

    "3 Idiots": "comedy",
    "PK": "comedy",
    "Munna Bhai M.B.B.S": "comedy",

    "Lagaan": "drama",
    "Swades": "drama",
    "Taare Zameen Par": "drama",

    "Dilwale Dulhania Le Jayenge": "romance",
    "Veer-Zaara": "romance",
    "Kabir Singh": "romance",

    "Stree": "horror",
    "Bhool Bhulaiyaa": "horror",
    "Raaz": "horror",

    "Drishyam": "thriller",
    "Andhadhun": "thriller",
    "Kahaani": "thriller"
}

def recommend_movies():
    result_list.delete(0, tk.END)

    user_genre = genre_entry.get()
    user_genre = user_genre.lower()

    if user_genre == "":
        result_list.insert(tk.END, "Please enter a genre")
        return

    found = False

    for movie in movies:
        if movies[movie] == user_genre:
            result_list.insert(tk.END, movie)
            found = True

    if found == False:
        result_list.insert(tk.END, "No movies found")

root = tk.Tk()
root.title("Movie Recommender")
root.geometry("400x350")

label = tk.Label(root, text="Enter genre (action, comedy, drama, romance, horror, thriller)")
label.pack(pady=10)

genre_entry = tk.Entry(root)
genre_entry.pack(pady=5)

recommend_button = tk.Button(root, text="Recommend", command=recommend_movies)
recommend_button.pack(pady=10)

result_label = tk.Label(root, text="Recommended Movies")
result_label.pack()

result_list = tk.Listbox(root, width=45, height=12)
result_list.pack(pady=5)

root.mainloop()