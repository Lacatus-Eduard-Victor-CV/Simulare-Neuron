import tkinter as tk
import math

global agr, selectat, iesire_tip, numar
a = 0.0
b = 0.0
agr = 1
selectat = 5
iesire_tip = "real"
numar = 0
lista_entry = []
lista_weights = []


def suma(inputs): return sum(inputs)
def minim(inputs): return min(inputs)
def maxim(inputs): return max(inputs)
def produs(inputs):
    p = 1
    for x in inputs:
        p *= x
    return p


def act_step(x, prag=0): return 1 if x >= prag else 0
def act_sign(x, prag=0): return 1 if x >= prag else -1
def act_linear(x, g=1, prag=0): return g * (x - prag)
def act_sigmoid(x, g=1, prag=0): return 1 / (1 + math.exp(-g * (x - prag)))
def act_tanh(x, g=1, prag=0): return math.tanh(g * (x - prag))


def neuron(agregare, activare, inputs, prag=0, g=1):
    y = agregare(inputs)
    z = activare(y, g, prag) if activare in [act_linear, act_sigmoid, act_tanh] else activare(y, prag)
    return y, z


def calculeaza():
    inputs = []
    global agr, selectat, iesire_tip
    for i, w in zip(lista_entry, lista_weights):
        try:
            val = float(i.get())
        except:
            val = 0.0
        try:
            wt = float(w.get())
        except:
            wt = 1.0
        inputs.append(val * wt) 

    if agr == 1: functie = suma
    elif agr == 2: functie = produs
    elif agr == 3: functie = minim
    elif agr == 4: functie = maxim

    theta = float(entry_theta.get() or 0)
    g = float(entry_g.get() or 1)

    if selectat == 5: act = act_step
    elif selectat == 6: act = act_sign
    elif selectat == 7: act = act_sigmoid
    elif selectat == 8: act = act_tanh
    elif selectat == 9: act = act_linear

    y, z = neuron(functie, act, inputs, prag=theta, g=g)

    if iesire_tip == "binar":
        z = 1 if z >= 0.5 else 0

    label5.config(text=f"Global Input: {y:.2f}")
    label6.config(text=f"Iesire neuron: {z:.2f}")


def sum_agr(): 
    global agr; agr=1
    label3.config(text="Agregare: Sum")
    
def prod_agr():
    global agr; agr=2
    label3.config(text="Agregare: Prod")
    
def min_agr():
    global agr; agr=3
    label3.config(text="Agregare: Min")
    
def max_agr():
    global agr; agr=4
    label3.config(text="Agregare: Max")


def step_act():
    global selectat; selectat=5
    label4.config(text="Activare: Step")
    
def sign_act():
    global selectat; selectat=6
    label4.config(text="Activare: Sign")
    
def sigmoid_act():
    global selectat; selectat=7
    label4.config(text="Activare: Sigmoid")
    
def tanh_act():
    global selectat; selectat=8
    label4.config(text="Activare: Tanh")
    
def linear_act():
    global selectat; selectat=9
    label4.config(text="Activare: Linear")
    

def set_real():
    global iesire_tip; iesire_tip="real"
    
def set_binar():
    global iesire_tip; iesire_tip="binar"
   

def aflnr():
    global numar, lista_entry, lista_weights
    try:
        numar = int(nr.get())
    except:
        numar = 0
    
    for e in lista_entry: e.destroy()
    for w in lista_weights: w.destroy()
    lista_entry = []
    lista_weights = []
    
    for i in range(numar):
        e = tk.Entry(root, width=10)
        e.grid(row=i+2, column=0, pady=5)
        lista_entry.append(e)

        w = tk.Entry(root, width=10)
        w.insert(0, "1") 
        w.grid(row=i+2, column=1, pady=5)
        lista_weights.append(w)


root = tk.Tk()
root.title("Simulare neuron artificial")
root.configure(bg="#FF8C00")

label = tk.Label(root, text="Numar intrari:", font=("Arial", 14), bg="#FF8C00")
label.grid(row=0, column=0, pady=10)
nr = tk.Entry(root, width=20)
nr.grid(row=1, column=0, pady=10)
buttonnr = tk.Button(root, text="OK", font=("Arial", 14), bg="red", command=aflnr, width=20)
buttonnr.grid(row=1, column=1, pady=10)

buton = tk.Button(root, text="Calculeaza", command=calculeaza, bg="red", width=20, font=("Arial", 14))
buton.grid(row=13, column=0, pady=20)

label1 = tk.Label(root, text="Alege functia de agregare:", font=("Arial", 14), bg="#FF8C00")
label1.grid(row=0, column=2, pady=10)
buton1 = tk.Button(root, text="Sum", command=sum_agr, bg="red", width=20, font=("Arial", 14))
buton2 = tk.Button(root, text="Prod", command=prod_agr, bg="red", width=20, font=("Arial", 14))
buton3 = tk.Button(root, text="Min", command=min_agr, bg="red", width=20, font=("Arial", 14))
buton4 = tk.Button(root, text="Max", command=max_agr, bg="red", width=20, font=("Arial", 14))
buton1.grid(row=1, column=2, pady=5)
buton2.grid(row=2, column=2, pady=5)
buton3.grid(row=3, column=2, pady=5)
buton4.grid(row=4, column=2, pady=5)

label2 = tk.Label(root, text="Alege functia de activare:", font=("Arial", 14), bg="#FF8C00")
label2.grid(row=0, column=3, pady=10)
buton5 = tk.Button(root, text="Step", command=step_act, bg="red", width=20, font=("Arial", 14))
buton6 = tk.Button(root, text="Sign", command=sign_act, bg="red", width=20, font=("Arial", 14))
buton7 = tk.Button(root, text="Sigmoid", command=sigmoid_act, bg="red", width=20, font=("Arial", 14))
buton8 = tk.Button(root, text="Tanh", command=tanh_act, bg="red", width=20, font=("Arial", 14))
buton9 = tk.Button(root, text="Linear", command=linear_act, bg="red", width=20, font=("Arial", 14))
buton5.grid(row=1, column=3, pady=5)
buton6.grid(row=2, column=3, pady=5)
buton7.grid(row=3, column=3, pady=5)
buton8.grid(row=4, column=3, pady=5)
buton9.grid(row=5, column=3, pady=5)

tk.Label(root, text="Theta:", font=("Arial", 14), bg="#FF8C00").grid(row=6, column=3, pady=10)
entry_theta = tk.Entry(root, width=10)
entry_theta.insert(0, "0")
entry_theta.grid(row=7, column=3, pady=10)

tk.Label(root, text="g:", font=("Arial", 14), bg="#FF8C00").grid(row=8, column=3, pady=10)
entry_g = tk.Entry(root, width=10)
entry_g.insert(0, "1")
entry_g.grid(row=9, column=3, pady=10)

btn_real = tk.Button(root, text="Iesire reala", command=set_real, bg="red", width=20, font=("Arial", 14))
btn_bin = tk.Button(root, text="Iesire binara", command=set_binar, bg="red", width=20, font=("Arial", 14))
btn_real.grid(row=10, column=3, pady=10)
btn_bin.grid(row=11, column=3, pady=10)

label3 = tk.Label(root, text="Agregare: ", font=("Arial", 14), bg="#FF8C00")
label4 = tk.Label(root, text="Activare: ", font=("Arial", 14), bg="#FF8C00")
label5 = tk.Label(root, text=f"Global Input: {a:.2f}", font=("Arial", 14), bg="#FF8C00")
label6 = tk.Label(root, text=f"Iesire neuron: {b:.2f}", font=("Arial", 14), bg="#FF8C00")
label3.grid(row=12, column=2, pady=10)
label5.grid(row=13, column=2, pady=10)
label4.grid(row=12, column=3, pady=10)
label6.grid(row=13, column=3, pady=10)

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)
root.grid_columnconfigure(3, weight=1)

root.mainloop()
