import tkinter as tk
from tkinter import ttk


class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None








class SinglyLinkedList:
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

        while zmienna is not None:
            if zmienna.value == value:
                return zmienna
            zmienna = zmienna.next_node
        return None

    def to_list(self):
        zmienna = self.head
        lista = []
        while zmienna is not None:
            lista.append(zmienna)
            zmienna = zmienna.next_node
        return lista

    def count_elements(self):
        return self._size

    #def to_list_reverse(self):









class DoublyLinkedList():
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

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


    def find(self, value):
        zmienna = self.head
        while zmienna is not None:
            if zmienna.value == value:
                return zmienna
            zmienna = zmienna.next_node

    def to_list(self):
        zmienna = self.head
        lista = []
        while zmienna is not None:
            lista.append(zmienna)
            zmienna = zmienna.next_node
        return lista

    def count_elements(self):
        return self._size

    def to_list_reverse(self):
        zmienna = self.tail
        lista = []
        while zmienna is not None:
            lista.append(zmienna)
            zmienna = zmienna.previous_node
        return lista










class CircularSinglyLinkedList:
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

        while zmienna is not None:
            if zmienna.value == value:
                return zmienna
            zmienna = zmienna.next_node
        return None

    def to_list(self):
        zmienna = self.head
        lista = []
        while zmienna is not None:
            lista.append(zmienna)
            zmienna = zmienna.next_node
        return lista

    def count_elements(self):
        return self._size

    #def to_list_reverse(self):







# --- UPROSZCZONY INTERFEJS TKINTER  --- BY GEMINI


# Zakładamy, że klasy Node, SinglyLinkedList i DoublyLinkedList są już wyżej

struktury = {
    "Lista Jednokierunkowa": SinglyLinkedList(),
    "Lista Dwukierunkowa": DoublyLinkedList()
}

aktualna_lista = struktury["Lista Jednokierunkowa"]


def zmien_liste(event):
    global aktualna_lista
    wybor = lista_wyboru.get()
    aktualna_lista = struktury[wybor]

    if wybor == "Lista Dwukierunkowa":
        przycisk_odwroc.config(state=tk.NORMAL)
    else:
        przycisk_odwroc.config(state=tk.DISABLED)

    odswiez_widok(f"Przełączono na: {wybor}")


def odswiez_widok(akcja="", zwrocono=None):
    wezel = aktualna_lista.head
    poprzedni = None
    bledy = []
    dwukierunkowa = (lista_wyboru.get() == "Lista Dwukierunkowa")

    if dwukierunkowa and wezel is not None and wezel.previous_node is not None:
        bledy.append("BŁĄD: head.previous_node nie wskazuje na None!")

    # Przejście po liście w celu sprawdzenia błędów wskaźników
    while wezel is not None:
        if dwukierunkowa and wezel.previous_node != poprzedni:
            bledy.append(f"BŁĄD przy [{wezel.value}]: zły previous_node!")

        poprzedni = wezel
        wezel = wezel.next_node

    if aktualna_lista.tail != poprzedni:
        bledy.append("BŁĄD: wskaźnik tail nie wskazuje na ostatni element!")

    # Rysowanie strzałek na podstawie prawdziwych połączeń
    if aktualna_lista.head is not None:
        wezel = aktualna_lista.head
        czesci = [str(wezel.value)]
        while wezel.next_node is not None:
            nastepny = wezel.next_node
            if dwukierunkowa and nastepny.previous_node == wezel:
                czesci.append(" ⇄ ")
            else:
                czesci.append(" → ")
            czesci.append(str(nastepny.value))
            wezel = nastepny
        tekst_listy = "".join(czesci)
    else:
        tekst_listy = "Lista jest pusta"

    head_txt = aktualna_lista.head.value if aktualna_lista.head else "None"
    tail_txt = aktualna_lista.tail.value if aktualna_lista.tail else "None"
    tekst_listy += f"\n(head: {head_txt}, tail: {tail_txt})"

    if bledy:
        tekst_listy += "\n" + "\n".join(bledy)

    etykieta_lista.config(text=f"Zawartość listy:\n{tekst_listy}")
    etykieta_rozmiar.config(text=f"Liczba elementów: {aktualna_lista.count_elements()}")

    status = f"Ostatnia akcja: {akcja}"
    if zwrocono is not None:
        status += f" (Zwrócono: {zwrocono})"
    etykieta_status.config(text=status)


def dodaj_poczatek():
    val = pole_wartosc.get()
    if val:
        aktualna_lista.add_at_beginning(val)
        pole_wartosc.delete(0, tk.END)
        odswiez_widok(f"add_at_beginning('{val}')")


def dodaj_koniec():
    val = pole_wartosc.get()
    if val:
        aktualna_lista.add_at_end(val)
        pole_wartosc.delete(0, tk.END)
        odswiez_widok(f"add_at_end('{val}')")


def usun_poczatek():
    wynik = aktualna_lista.remove_from_beginning()
    pole_wartosc.delete(0, tk.END)
    odswiez_widok("remove_from_beginning()", wynik)


def usun_koniec():
    wynik = aktualna_lista.remove_from_end()
    pole_wartosc.delete(0, tk.END)
    odswiez_widok("remove_from_end()", wynik)


def usun_wartosc():
    val = pole_wartosc.get()
    if val:
        wynik = aktualna_lista.remove_value(val)
        pole_wartosc.delete(0, tk.END)
        odswiez_widok(f"remove_value('{val}')", wynik)


def szukaj():
    val = pole_wartosc.get()
    if val:
        wynik = aktualna_lista.find(val)
        pole_wartosc.delete(0, tk.END)
        info = f"Node('{wynik.value}')" if wynik else "None"
        odswiez_widok(f"find('{val}')", info)


def na_liste():
    wynik = aktualna_lista.to_list()
    pole_wartosc.delete(0, tk.END)
    wartosci = [str(n.value) if hasattr(n, 'value') else str(n) for n in wynik]
    odswiez_widok("to_list()", wartosci)


def policz():
    wynik = aktualna_lista.count_elements()
    pole_wartosc.delete(0, tk.END)
    odswiez_widok("count_elements()", wynik)


def na_liste_odwrotnie():
    if hasattr(aktualna_lista, 'to_list_reverse'):
        wynik = aktualna_lista.to_list_reverse()
        pole_wartosc.delete(0, tk.END)
        wartosci = [str(n.value) if hasattr(n, 'value') else str(n) for n in wynik]
        odswiez_widok("to_list_reverse()", wartosci)


okno = tk.Tk()
okno.title("Tester List")
okno.geometry("520x480")

tk.Label(okno, text="Wybierz listę:", font=("Arial", 10, "bold")).pack(pady=5)
lista_wyboru = ttk.Combobox(okno, values=list(struktury.keys()), state="readonly", width=25)
lista_wyboru.set("Lista Jednokierunkowa")
lista_wyboru.pack(pady=5)
lista_wyboru.bind("<<ComboboxSelected>>", zmien_liste)

tk.Label(okno, text="Wartość:").pack(pady=5)
pole_wartosc = tk.Entry(okno, width=30)
pole_wartosc.pack(pady=5)

ramka = tk.Frame(okno)
ramka.pack(pady=10)

przyciski = [
    ("add_at_beginning()", dodaj_poczatek, 0, 0),
    ("add_at_end()", dodaj_koniec, 0, 1),
    ("remove_from_beginning()", usun_poczatek, 1, 0),
    ("remove_from_end()", usun_koniec, 1, 1),
    ("remove_value()", usun_wartosc, 2, 0),
    ("find()", szukaj, 2, 1),
    ("to_list()", na_liste, 3, 0),
    ("count_elements()", policz, 3, 1),
]

for tekst, funkcja, wiersz, kolumna in przyciski:
    tk.Button(ramka, text=tekst, width=22, command=funkcja).grid(row=wiersz, column=kolumna, padx=5, pady=4)

przycisk_odwroc = tk.Button(ramka, text="to_list_reverse()", width=46, command=na_liste_odwrotnie, state=tk.DISABLED)
przycisk_odwroc.grid(row=4, column=0, columnspan=2, padx=5, pady=4)

etykieta_rozmiar = tk.Label(okno, text="Liczba elementów: 0", font=("Arial", 10))
etykieta_rozmiar.pack(pady=5)

etykieta_lista = tk.Label(okno, text="Zawartość listy:\nLista jest pusta\n(head: None, tail: None)", font=("Arial", 12, "bold"), fg="green")
etykieta_lista.pack(pady=10)

etykieta_status = tk.Label(okno, text="Ostatnia akcja: Brak", font=("Arial", 9, "italic"), fg="blue")
etykieta_status.pack(pady=5)

okno.mainloop()