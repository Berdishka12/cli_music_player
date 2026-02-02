import json
import os
import pygame

DATA_FILE = "data.json"

is_playing = False
is_paused = False
current_song_index = -1

# ---------- DATA ----------
def load_data():
    if not os.path.exists(DATA_FILE):
        return {"artists": [], "songs": []}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("⚠️ data.json corrupted or empty. Resetting.")
        return {"artists": [], "songs": []}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# ---------- FEATURES ----------
def add_artist(data):
    name = input("Artist name: ").strip()
    if name in data["artists"]:
        print("Artist already exists.")
        return
    data["artists"].append(name)
    save_data(data)
    print("Artist added.")

def add_song(data):
    if not data["artists"]:
        print("Add an artist first.")
        return

    title = input("Song title: ").strip()

    print("Choose artist:")
    for i, artist in enumerate(data["artists"], 1):
        print(f"{i}. {artist}")

    try:
        artist = data["artists"][int(input("Number: ")) - 1]
    except:
        print("Invalid artist.")
        return

    path = os.path.normpath(input("Audio file path: ").strip())
    if not os.path.isfile(path):
        print("File not found.")
        return

    data["songs"].append({
        "title": title,
        "artist": artist,
        "path": path
    })
    save_data(data)
    print("Song added.")

def play_song(data):
    global is_playing, is_paused, current_song_index
    if not data["songs"]:
        print("No songs available.")
        return

    for i, song in enumerate(data["songs"], 1):
        print(f"{i}. {song['title']} - {song['artist']}")

    try:
        current_song_index = int(input("Choose song: ")) - 1
        song = data["songs"][current_song_index]
    except:
        print("Invalid choice.")
        return

    pygame.mixer.music.load(song["path"])
    pygame.mixer.music.play()
    is_playing = True
    is_paused = False
    print(f"Now playing: {song['title']} - {song['artist']}")

def toggle_pause():
    global is_paused
    if not is_playing:
        return
    if is_paused:
        pygame.mixer.music.unpause()
        is_paused = False
        print("Resumed.")
    else:
        pygame.mixer.music.pause()
        is_paused = True
        print("Paused.")

def next_song(data):
    global current_song_index
    if current_song_index == -1:
        return
    current_song_index = (current_song_index + 1) % len(data["songs"])
    song = data["songs"][current_song_index]
    pygame.mixer.music.load(song["path"])
    pygame.mixer.music.play()
    print(f"Now playing: {song['title']} - {song['artist']}")

def prev_song(data):
    global current_song_index
    if current_song_index == -1:
        return
    current_song_index = (current_song_index - 1) % len(data["songs"])
    song = data["songs"][current_song_index]
    pygame.mixer.music.load(song["path"])
    pygame.mixer.music.play()
    print(f"Now playing: {song['title']} - {song['artist']}")

def stop_song():
    global is_playing, is_paused, current_song_index
    pygame.mixer.music.stop()
    is_playing = False
    is_paused = False
    current_song_index = -1
    print("Stopped.")

# ---------- DELETE ----------
def delete_song(data):
    if not data["songs"]:
        print("No songs to delete.")
        return

    print("Choose a song to delete:")
    for i, song in enumerate(data["songs"], 1):
        print(f"{i}. {song['title']} - {song['artist']}")

    try:
        index = int(input("Number: ")) - 1
        song = data["songs"].pop(index)
        save_data(data)
        print(f"Song '{song['title']}' deleted.")
        global current_song_index, is_playing
        if is_playing and current_song_index == index:
            stop_song()
    except:
        print("Invalid input.")

def delete_artist(data):
    if not data["artists"]:
        print("No artists to delete.")
        return

    print("Choose an artist to delete:")
    for i, artist in enumerate(data["artists"], 1):
        print(f"{i}. {artist}")

    try:
        index = int(input("Number: ")) - 1
        artist = data["artists"].pop(index)
        data["songs"] = [s for s in data["songs"] if s["artist"] != artist]
        save_data(data)
        print(f"Artist '{artist}' and their songs deleted.")
        global current_song_index, is_playing
        if is_playing:
            stop_song()
    except:
        print("Invalid input.")

# ---------- MAIN ----------
def main():
    global is_playing
    pygame.mixer.init()
    data = load_data()

    while True:
        # AUTOPLAY NEXT SONG
        if is_playing and not is_paused and not pygame.mixer.music.get_busy():
            next_song(data)

        if is_playing:
            print("\n--- PLAYER (PLAYING) ---")
            print("1. Play / Pause")
            print("2. Next")
            print("3. Previous")
            print("4. Stop")
            print("5. Exit")
        else:
            print("\n--- MUSIC PLAYER ---")
            print("1. Add Artist")
            print("2. Add Song")
            print("3. Play Song")
            print("4. Delete Song")
            print("5. Delete Artist")
            print("6. Exit")

        choice = input("Choose: ").strip()

        if is_playing:
            if choice == "1":
                toggle_pause()
            elif choice == "2":
                next_song(data)
            elif choice == "3":
                prev_song(data)
            elif choice == "4":
                stop_song()
            elif choice == "5":
                stop_song()
                break
        else:
            if choice == "1":
                add_artist(data)
            elif choice == "2":
                add_song(data)
            elif choice == "3":
                play_song(data)
            elif choice == "4":
                delete_song(data)
            elif choice == "5":
                delete_artist(data)
            elif choice == "6":
                break

if __name__ == "__main__":
    main()
