window = tk.Tk()
window.title("Привет")
window.geometry("400x600")





def click():
    sas = tk.Label(text_label, text='Сегодня среда' )
    sas.pack()
text_label = tk.Label(window, text='',
                      foreground='white',
                      background='indian red',
                      font=('Times New Roman', 26, 'bold'),
                      padx=10,
                      pady=10,
                      width =20)
text_label.pack()     
text_button = tk.Button(window, text='Нажать',
                        background='indian red',
                        foreground='white',
                        font=('Times New Roman', 16),
                        padx=10,
                        pady=10,
                        command=click)
                        
text_button.pack(pady=10)


def stop():
    labe = tk.Label(text_label, text="", end='')
    labe.pack()


te_button = tk.Button(window, text='Очистить от нечисти',
                        background='indian red',
                        foreground='white',
                        font=('Times New Roman', 16),
                        padx=10,
                        pady=10,
                        command=stop)
                        
te_button.pack(pady=10)



window.mainloop()
