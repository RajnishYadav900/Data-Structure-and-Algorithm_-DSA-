from random import randint
class Track:
    def __init__(self,title,artist):
        self.title=title
        self.artist=artist
        self.length=randint(5,10)
        
    def show(self):
        print(F"{self.title} {self.artist} {self.length} min")  
t1=Track("summer time sadness")          
        
# class Playlist:
#     def __init__(self):
#          self.queue=[]
#     def add_Song(self,track):
#         self.queue.append(track)
#     def play_Song(self):
#         if len(self.queue)==0:
#             print("playlist is empty")
#         else:
#             song=self.queue.pop(0)
#             print("now playing...")
#             song.show()
#     def current_song(self):
#         if len(self.queue)==0:
#             print("no current song available")
#         else:
#             print("current song.")
#             self.queue[0].show()
#     def show_playlist(self):
#         if len(self.queue)==0:
#             print("playlist is empty")
#         else:
#             print("playlist:")
#             for song in self.queue:
#                 song.show()
             
# Playlist=Playlist()
# while True:
#     print("\n1.Add song")               
#     print("2.play song")               
#     print("3.Current song")               
#     print("4.Show playlist")               
#     print("5. exit") 
    
#     choice=int(input("enter choice:"))
#     if choice==1:
#         title=input("enter song titile:")
#         artist=input("enter artist name:")
#         track=Track(title,artist)
#         Playlist.add_Song(track) 
#     elif choice==2:
#         Playlist.play_Song()
#     elif choice==3:
#         Playlist.current_song()
#     elif choice==4:
#         Playlist.show_playlist()
#     elif choice==5:
#         print("program ended")
#     else:
#         print("invalid choice")                                 
                                