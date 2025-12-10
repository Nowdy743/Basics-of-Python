

#list called playlist
playlist =["Lovely","Halo","Buga","Wash","Cough"]
print(playlist)

# Tuple Top_artists
Top_artists =("Beyonce","Shatta Wale","Kizz Daniel","Billie Ellish")
print(Top_artists)

# new list My_music
My_music = [playlist,Top_artists]
print(My_music)

# print how many items are in My_Music should be 2
print("Total items in My_Music",len(My_music))

#print Third song from playlist
print("Third song:", playlist[2])

 #Change the first song in playlist to "Perfect"
playlist[0] = "Perfect"

#Add the song "Blinding Lights" to the end of playlist
playlist.append("Blinding Lights")

#Print the complete updated playlist
print("Updated playlist:", playlist)
