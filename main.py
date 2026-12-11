import tkinter as tk
from tkinter import ttk






class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None








class SinglyLinkedList:
    strzalka = "->"

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)
        new_node.next_node = self.head

        if self.head is None:
            self.tail = new_node
            self.tail = new_node
        self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None

        removed_value = self.head.value
        self.head = self.head.next_node

        if self.head is None:
            self.tail = None

        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None

        if self.head == self.tail:
            return self.remove_from_beginning()

        removed_value = self.tail.value

        zmienna = self.head
        while zmienna.next_node != self.tail:
            zmienna = zmienna.next_node

        zmienna.next_node = None
        self.tail = zmienna

        self._size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None

        if self.head.value == value:
            return self.remove_from_beginning()

        zmienna = self.head
        while zmienna.next_node is not None:
            if zmienna.next_node.value == value:
                removed_value = zmienna.next_node.value

                if zmienna.next_node == self.tail:
                    self.tail = zmienna

                zmienna.next_node = zmienna.next_node.next_node

                self._size -= 1
                return removed_value

            zmienna = zmienna.next_node

        return None


    def find(self, value):
        zmienna = self.head

        for _ in range(self._size):
            if zmienna.value == value:
                return zmienna
            zmienna = zmienna.next_node
        return None


    def to_list(self):
        zmienna = self.head
        lista = []
        for _ in range(self._size):
            lista.append(zmienna.value)
            zmienna = zmienna.next_node
        return lista


    def count_elements(self):
        return self._size


    def display(self):
        if self.head is None:
            return "Lista jest pusta"
        return self.strzalka.join(str(v) for v in self.to_list())








class DoublyLinkedList(SinglyLinkedList):
    strzalka = "<->"

    def add_at_beginning(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:  # jest juz [3]
            new_node.next_node = self.head  #  4 -> 3
            self.head.previous_node = new_node # 4 <-> 3
            self.head = new_node  # 4 to teraz head

        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None

        removed_value = self.head.value
        self.head = self.head.next_node



        if self.head is None:
            self.tail = None
        else:
            self.head.previous_node = None

        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.tail is None:
            return None

        if self.head == self.tail:
            return self.remove_from_beginning()

        removed_value = self.tail.value
        self.tail = self.tail.previous_node
        self.tail.next_node = None

        self._size -= 1
        return removed_value

    def remove_value(self, value):


        if self.head is None:
            return None

        if self.head.value == value:
            return self.remove_from_beginning()

        #szukamy
        zmienna = self.head
        while zmienna is not None:
            if zmienna.value == value:
                break
            zmienna = zmienna.next_node

        if zmienna is None:
            return None
        if zmienna == self.tail:
            return self.remove_from_end()

        removed_value = zmienna.value
        zmienna.previous_node.next_node = zmienna.next_node
        zmienna.next_node.previous_node = zmienna.previous_node

        self._size -= 1
        return removed_value


    def to_list_reverse(self):
        zmienna = self.tail
        lista = []
        for _ in range(self._size):
            lista.append(zmienna.value)
            zmienna = zmienna.previous_node
        return lista






class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head

    # BEZ ZMIAN
    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head

    def remove_from_beginning(self):
        if self.tail is not None:
            self.tail.next_node = None
        removed_value = super().remove_from_beginning()
        if self.tail is not None:
            self.tail.next_node = self.head
        return removed_value

    def remove_from_end(self):
        if self.tail is not None:
            self.tail.next_node = None
        removed_value = super().remove_from_end()
        if self.tail is not None:
            self.tail.next_node = self.head
        return removed_value


    def remove_value(self, value):
        if self.tail is not None:
            self.tail.next_node = None
        removed_value = super().remove_value(value)
        if self.tail is not None:
            self.tail.next_node = self.head
        return removed_value





class CircularDoublyLinkedList(DoublyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail

    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail

    def remove_from_beginning(self):
        if self.tail is not None:
            self.tail.next_node = None
            self.head.previous_node = None
        removed_value = super().remove_from_beginning()
        if self.tail is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return removed_value

    def remove_from_end(self):
        if self.tail is not None:
            self.tail.next_node = None
            self.head.previous_node = None
        removed_value = super().remove_from_end()
        if self.tail is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return removed_value

    def remove_value(self, value):
        if self.tail is not None:
            self.tail.next_node = None
            self.head.previous_node = None
        removed_value = super().remove_value(value)
        if self.tail is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return removed_value



class QueueFIFO(SinglyLinkedList):
    def enqueue(self, value):
        self.add_at_end(value)

    def dequeue(self):
        return self.remove_from_beginning()

    def peek(self):
        if self.head is None:
            return None
        return self.head.value


class StackLIFO(SinglyLinkedList):
    def push(self, value):
        self.add_at_beginning(value)

    def pop(self):
        return self.remove_from_beginning()

    def peek(self):
        if self.head is None:
            return None
        return self.head.value



# Interejs graficzny stworzony z wykorzystaniem AI Claude

STRUKTURY = {
    "Lista jednokierunkowa": SinglyLinkedList,
    "Lista dwukierunkowa": DoublyLinkedList,
    "Lista cykliczna jednokierunkowa": CircularSinglyLinkedList,
    "Lista cykliczna dwukierunkowa": CircularDoublyLinkedList,
    "Kolejka FIFO": QueueFIFO,
    "Stos LIFO": StackLIFO,
}

app_window = tk.Tk()
app_window.title("Struktury danych")
app_window.geometry("900x520")

struktury = {nazwa: klasa() for nazwa, klasa in STRUKTURY.items()}
stan = {"poz": None}

wybor = tk.StringVar(value="Lista jednokierunkowa")
wpis = tk.StringVar()
komunikat = tk.StringVar()
info = tk.StringVar()
wynik = tk.StringVar()


def aktualna():
    return struktury[wybor.get()]


def pobierz_liczbe():
    tekst = wpis.get().strip()
    try:
        liczba = int(tekst)
    except ValueError:
        komunikat.set(f"Błąd: wpis „{tekst}” nie jest liczbą całkowitą.")
        return None
    komunikat.set("")
    return liczba


def zakoncz(tekst, poz=None):
    stan["poz"] = poz
    wynik.set(f"Ostatnia operacja: {tekst}")
    wpis.set("")
    pole_wpisu.focus_set()
    odswiez()


def dodaj(metoda, opis):
    liczba = pobierz_liczbe()
    if liczba is None:
        return
    getattr(aktualna(), metoda)(liczba)
    zakoncz(f"{opis} {liczba}")


def usun(metoda, opis):
    komunikat.set("")
    usuniety = getattr(aktualna(), metoda)()
    if usuniety is None:
        zakoncz("struktura jest pusta")
    else:
        zakoncz(f"{opis} {usuniety}")


def usun_wartosc():
    liczba = pobierz_liczbe()
    if liczba is None:
        return
    usuniety = aktualna().remove_value(liczba)
    if usuniety is None:
        zakoncz(f"nie znaleziono wartości {liczba}")
    else:
        zakoncz(f"usunięto wartość {usuniety}")


def szukaj():
    liczba = pobierz_liczbe()
    if liczba is None:
        return
    s = aktualna()
    if s.find(liczba) is None:
        zakoncz(f"nie znaleziono wartości {liczba}")
    else:
        poz = s.to_list().index(liczba)
        zakoncz(f"znaleziono wartość {liczba} na pozycji {poz + 1}", poz)


def peek():
    komunikat.set("")
    wartosc = aktualna().peek()
    if wartosc is None:
        zakoncz("kolejka jest pusta")
    else:
        zakoncz(f"pierwszy element: {wartosc}", 0)


def zrob_przyciski(event=None):
    for przycisk in ramka.winfo_children():
        przycisk.destroy()
    nazwa = wybor.get()
    if nazwa == "Kolejka FIFO":
        przyciski = [
            ("Enqueue", lambda: dodaj("enqueue", "enqueue")),
            ("Dequeue", lambda: usun("dequeue", "dequeue")),
            ("Peek", peek),
        ]
    elif nazwa == "Stos LIFO":
        przyciski = [
            ("Push", lambda: dodaj("push", "push")),
            ("Pop", lambda: usun("pop", "pop")),
        ]
    else:
        przyciski = [
            ("Dodaj na początku", lambda: dodaj("add_at_beginning", "dodano na początku")),
            ("Dodaj na końcu", lambda: dodaj("add_at_end", "dodano na końcu")),
            ("Usuń z początku", lambda: usun("remove_from_beginning", "usunięto z początku")),
            ("Usuń z końca", lambda: usun("remove_from_end", "usunięto z końca")),
            ("Usuń wartość", usun_wartosc),
            ("Szukaj", szukaj),
        ]
    for tekst, komenda in przyciski:
        ttk.Button(ramka, text=tekst, command=komenda).pack(side="left", padx=3)
    komunikat.set("")
    wynik.set("Ostatnia operacja: -")
    stan["poz"] = None
    odswiez()


def odswiez():
    s = aktualna()
    wartosci = s.to_list()
    if wartosci:
        info.set(f"Początek: {wartosci[0]}    Koniec: {wartosci[-1]}    "
                 f"Liczba elementów: {s.count_elements()}")
    else:
        info.set("Początek: -    Koniec: -    Liczba elementów: 0")
    rysuj(s, wartosci)


def rysuj(s, wartosci):
    plotno.delete("all")
    if not wartosci:
        plotno.create_text(20, 110, text="Struktura jest pusta", anchor="w", font=("Arial", 14))
        plotno.config(scrollregion=(0, 0, 1, 220))
        return

    dwa = isinstance(s, DoublyLinkedList)
    cykl = isinstance(s, (CircularSinglyLinkedList, CircularDoublyLinkedList))
    szer, wys, odstep, x0, y0 = 70, 40, 50, 40, 90
    n = len(wartosci)
    srodki = []

    for i, wartosc in enumerate(wartosci):
        x = x0 + i * (szer + odstep)
        kolor = "#ffe066" if i == stan["poz"] else "#cfe8ff"
        plotno.create_rectangle(x, y0, x + szer, y0 + wys, fill=kolor, width=2)
        plotno.create_text(x + szer / 2, y0 + wys / 2, text=str(wartosc), font=("Arial", 13, "bold"))
        srodki.append(x + szer / 2)

    for i in range(n - 1):
        xa = x0 + i * (szer + odstep) + szer
        xb = xa + odstep
        if dwa:
            plotno.create_line(xa, y0 + 12, xb, y0 + 12, arrow=tk.LAST, width=2)
            plotno.create_line(xb, y0 + wys - 12, xa, y0 + wys - 12, arrow=tk.LAST, width=2)
        else:
            plotno.create_line(xa, y0 + wys / 2, xb, y0 + wys / 2, arrow=tk.LAST, width=2)

    if isinstance(s, StackLIFO):
        etykiety = ("szczyt", "dno")
    else:
        etykiety = ("początek", "koniec")
    if n == 1:
        plotno.create_text(srodki[0], y0 - 12, text=f"{etykiety[0]} / {etykiety[1]}", font=("Arial", 9, "bold"))
    else:
        plotno.create_text(srodki[0], y0 - 12, text=etykiety[0], font=("Arial", 9, "bold"))
        plotno.create_text(srodki[-1], y0 - 12, text=etykiety[1], font=("Arial", 9, "bold"))

    if cykl:
        xf, xl = srodki[0], srodki[-1]
        dol = y0 + wys
        plotno.create_line(xl + 28, dol, xl + 28, dol + 30, xf - 28, dol + 30, xf - 28, dol,
                           arrow=tk.LAST, width=2, fill="#e67e22")
        plotno.create_text((xf + xl) / 2, dol + 45, text="powrót do początku (tail → head)",
                           fill="#e67e22")
        if dwa:
            plotno.create_line(xf + 28, y0, xf + 28, y0 - 35, xl - 28, y0 - 35, xl - 28, y0,
                               arrow=tk.LAST, width=2, fill="#e67e22")
            plotno.create_text((xf + xl) / 2, y0 - 48, text="powrót do końca (head → tail)",
                               fill="#e67e22")

    plotno.config(scrollregion=(0, 0, 2 * x0 + n * szer + (n - 1) * odstep, 220))


gora = tk.Frame(app_window)
gora.pack(fill="x", padx=10, pady=10)
combo = ttk.Combobox(gora, textvariable=wybor, values=list(STRUKTURY), state="readonly", width=32)
combo.pack(side="left")
combo.bind("<<ComboboxSelected>>", zrob_przyciski)
tk.Label(gora, text="Liczba całkowita:").pack(side="left", padx=(15, 5))
pole_wpisu = ttk.Entry(gora, textvariable=wpis, width=12)
pole_wpisu.pack(side="left")
pole_wpisu.bind("<Return>", lambda e: ramka.winfo_children()[0].invoke())


tk.Label(app_window, textvariable=komunikat, fg="red").pack(anchor="w", padx=10)

ramka = tk.Frame(app_window)
ramka.pack(fill="x", padx=10, pady=5)

plotno = tk.Canvas(app_window, bg="white", height=220)
plotno.pack(fill="both", expand=True, padx=10, pady=5)
pasek = ttk.Scrollbar(app_window, orient="horizontal", command=plotno.xview)
pasek.pack(fill="x", padx=10)
plotno.config(xscrollcommand=pasek.set)

tk.Label(app_window, textvariable=info, font=("Arial", 11)).pack(anchor="w", padx=10, pady=(8, 0))
tk.Label(app_window, textvariable=wynik, font=("Arial", 11, "bold")).pack(anchor="w", padx=10, pady=(0, 10))

zrob_przyciski()
pole_wpisu.focus_set()
app_window.mainloop()