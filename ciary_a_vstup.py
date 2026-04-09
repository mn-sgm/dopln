import tkinter
from random import *
canvas = tkinter.Canvas(bg="white", width=800, height=600)
canvas.pack()

def nakresli(suradnice):
    x = suradnice.x
    y = suradnice.y
    pocet_ciar = int(vstup1.get())
    
    for i in range(pocet_ciar):
        canvas.create_line(x, y, x, y+100)
        x = x + 10

def tlacidlo_mazania():
    canvas.delete("all")

tlacidlo_mazania = tkinter.Button(text='Zmaž', command=tlacidlo_mazania)
tlacidlo_mazania.pack()

vstup1 = tkinter.Entry()
vstup1.pack()

canvas.bind("<Button-1>", nakresli)
