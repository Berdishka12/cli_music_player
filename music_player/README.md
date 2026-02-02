PROMPTS:

I want to create a Python CLI music player where I can manage artists and create playlists with songs with using Pygame library.

Can I use real audio files in the player and assign custom titles to them in the code?

Can the player actually play songs in the CLI, and not just store them?

I am having issues with file paths — the CLI says “file not found” even when the path is correct. Can you help me fix it?

Can we use a small database or JSON file so I don’t have to re-create artists every time?

Can we prevent adding or deleting artists/songs while a song is currently playing?

Can we use a JSON file for storing data so it loads at the start of the program?

Can we combine pause and resume into a single toggle and add next and previous song functionality?

Can we add functions to delete a song or an artist (and all their songs) safely from the player?

Explanation:

this is a python cli music player it saves artists and songs in a json file you can add artists add songs play a song pause or resume it go to next or previous song stop it delete songs or delete artists it keeps track of the current song and automatically plays the next one when it ends pygame plays music in the background so the cli works while music plays the menu changes if a song is playing or not everything is saved to json and it works even if the file is empty or broken you can later add shuffle repeat or other features