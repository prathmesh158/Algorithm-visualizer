import tkinter as tk
import random
root = tk.Tk()

root.title("Algovisualizer")
root.geometry("900x600")
root.configure(bg="#1e1e2e")

headline = tk.Label(root,text="ALGO VISUALIZER",font =('Arial',24,'bold'),fg='white',bg='#1e1e2e')
headline.pack()

canvas = tk.Canvas(root,width = 800,height = 350,bg ='#313244',highlightthickness = 1)
canvas.pack(pady=20)

def draw_bars(heights):
    canvas.delete("all")

    for i in range(len(numbers)):
        x = 50 + i*100
        height = heights[i]
        canvas.create_rectangle(x,200-height,x+50,200,fill ='blue')
        canvas.create_text(x+25,200-height-15,text =str(height),fill ='white')

numbers =[]
i =0
j=0
def generate():
    global numbers
    numbers = [random.randint(20,250)for i in range(8)]
    draw_bars(numbers)

btn = tk.Button(root,text ="Generate bars",command = generate)
btn.pack(pady =20)

def bubble_sort():
        global numbers, i, j

        if i < len(numbers):
            if j < len(numbers) - 1 - i:

                if numbers[j] > numbers[j + 1]:
                    numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

                draw_bars(numbers)
                j += 1
                root.after(500, bubble_sort)

            else:
                i += 1
                j = 0
                root.after(500, bubble_sort)

def start_sort():
    global numbers,i,j
    i=0
    j=0
    bubble_sort()

sort_btn = tk.Button(root,text ="Bubble sort",command = start_sort)
sort_btn.pack(pady=10)

def test():
    print("after 2 secounds")
root.after(2000,test)

root.mainloop()