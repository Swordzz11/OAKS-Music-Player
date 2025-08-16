from tkinter import *
from tkinter import Tk
from tkinter import filedialog
from pygame import mixer
import os
import pygame

root=Tk()
root.title('OAKS MUSIC PLAYER')
root.geometry("920x670+290+85")
root.configure(bg = "black")
root.resizable(False, False)
mixer.init()

def Add_Music():
    path = filedialog.askdirectory()
    if path:
        os.chdir(path)
        songs = os.listdir(path)
 
        for song in songs:
            if song.endswith(".mp3"):
                Playlist.insert(END, song)
 
def Play_Music():
    song = Playlist.get(ACTIVE)
    next_one = Playlist.curselection()
    next_one = next_one[0]
    mixer.music.load(song)
    mixer.music.play(loops=0)
    mixer.music.set_endevent()
    song = Playlist.get(ACTIVE)
    mixer.music.queue(song)

def play_next():
    song = Playlist.get(ACTIVE)
    next_song = Playlist.curselection()
    next_song = next_song[0] + 1
    next_song_name = Playlist.get(next_song)
    mixer.music.load(song)
    mixer.music.play()

    Playlist.select_clear(0,'end')
    Playlist.activate(next_song)
    Playlist.select_set(next_song)

def previous():
    song = Playlist.get(ACTIVE)
    next_song = Playlist.curselection()
    next_song = next_song[0] - 1
    next_song_name = Playlist.get(next_song)
    mixer.music.load(song)
    mixer.music.play()

    Playlist.select_clear(0,'end')
    Playlist.activate(next_song)
    Playlist.select_set(next_song)


Top_Image = PhotoImage(file="top.png")
Label(root, image=Top_Image, bg="black").pack()
 

logo_Image = PhotoImage(file="logo.png")
Label(root, image=logo_Image, bg="black").place(x=55, y=115)

Button_Play = PhotoImage(file="play.png")
Button(root, image=Button_Play, bg="black", bd=0, command=Play_Music).place(x=100, y=400)
 
Button_Stop = PhotoImage(file="stop.png")
Button(root, image=Button_Stop, bg="black", bd=0, command=mixer.music.stop).place(x=30, y=500)
 
Button_Resume = PhotoImage(file="resume.png")
Button(root, image=Button_Resume, bg="black", bd=0, command=mixer.music.unpause).place(x=115, y=500)
 
Button_Pause = PhotoImage(file="pause.png")
Button(root, image=Button_Pause, bg="black", bd=0, command=mixer.music.pause).place(x=200, y=500)

Button_Next = PhotoImage(file="Next.png")
Button(root, image=Button_Next, bg='black', bd=0 , command=play_next).place(x=190, y=395)

Button_Previous = PhotoImage(file="Previous.png")
Button(root, image=Button_Previous, bg='black', bd=0 , command=previous).place(x=10, y=395) 

Menu = PhotoImage(file="Bg.png")
Label(root, image=Menu, bg="black").pack(padx=10, pady=50, side=RIGHT)
 
Frame_Music = Frame(root, bd=2, relief = RAISED)
Frame_Music.place(x=330, y=350, width=560, height=250)

Button(root, text="Browse Folder", width=15, height=2, font=("Algerian",12,),fg="Black", bg="#b4abc9", command= Add_Music).place(x=330, y=300)
 
Scroll = Scrollbar(Frame_Music)
Playlist = Listbox(Frame_Music, width=100, font=("Comic sans ms",10), bg="black", fg="White", selectbackground="lightblue", cursor="hand2", bd=0, yscrollcommand=Scroll.set)
Scroll.config(command=Playlist.yview)
Scroll.pack(side=RIGHT, fill=Y)
Playlist.pack(side=LEFT, fill=BOTH)
 
root.mainloop()
