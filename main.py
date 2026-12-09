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

        self.head = new_node
        self._size += 1

    def add_at_end(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self._size +=1

    def remove_from_beginning(self):
        if self.head is None:
            return None

        removed_value = self.head.value
        self.head = self.head.next_node
        self._size -= 1

        if self.head is None:
            self.tail = None

        return removed_value

    def remove_from_end(self):
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            zmienna = self.head
            while zmienna.next_node != self.tail:
                zmienna = zmienna.next_node
            zmienna.next_node = None
            self.tail = zmienna
        self._size -= 1
        removed_value = self.tail.value


        if self.head is None:
            self.tail = None
        return  removed_value

    def remove_value(self,value):
        zmienna = self.head
        return value


import tkinter as tk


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
        self._size -= 1

        if self.head is None:
            self.tail = None

        return removed_value

    def remove_from_end(self):
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            zmienna = self.head
            while zmienna.next_node != self.tail:
                zmienna = zmienna.next_node
            zmienna.next_node = None
            self.tail = zmienna
        self._size -= 1

        if self.head is None:
            self.tail = None
        return removed_value

    def remove_value(self, value):
        zmienna = self.head

        if self.head is None:
            return None

        if self.head.value == value:
            removed_value = self.head.value
            self.head = self.head.next_node
            self._size -= 1

            if self.head is None:
                self.taile = None

            return removed_value

        while zmienna.next_node is not None:
            if zmienna.next_node.value == value:
                removed_value = zmienna.next_node.value

                if zmienna.next_node == self.tail:
                    self.tail = zmienna


                zmienna.next_node = zmienna.next_node.next_node
                self._size -= 1
                return removed_value


            zmienna = zmienna.next_node


        #??????????????????

    def find(self,value):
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

    #def to_list_reverse(self):

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)

        new_node.next_node = self.head
        if self.head is None:
            self.head = new_node
            self.tail = new_node

        self.head = new_node
        self._size += 1








# --- UPROSZCZONY INTERFEJS TKINTER  --- BY GEMINI

# Słownik przechowujący instancje list (muszą być zdefiniowane w Twoim kodzie)
struktury = {
    "Lista Jednokierunkowa": SinglyLinkedList(),
    "Lista Dwukierunkowa": DoublyLinkedList()
}

# Główny wskaźnik na aktywną listę
moja_lista = struktury["Lista Jednokierunkowa"]


def zmiana_struktury(event):
    """Przełącza aktualną strukturę danych w zależności od wyboru w Combobox."""
    global moja_lista
    wybrana = combo_wybor.get()
    moja_lista = struktury[wybrana]

    # Przycisk to_list_reverse() działa tylko dla listy dwukierunkowej
    if wybrana == "Lista Dwukierunkowa":
        btn_reverse.config(state=tk.NORMAL)
    else:
        btn_reverse.config(state=tk.DISABLED)

    odswiez_i_pokaz_liste(f"Zmieniono strukturę na: {wybrana}")


def odswiez_i_pokaz_liste(operacja="", wynik_operacji=None):
    """Pobiera dane z aktywnej struktury i odświeża napisy w GUI."""
    elementy_tekstowe = []
    aktualny_wezel = moja_lista.head
    while aktualny_wezel is not None:
        elementy_tekstowe.append(str(aktualny_wezel.value))
        aktualny_wezel = aktualny_wezel.next_node

    if elementy_tekstowe:
        if combo_wybor.get() == "Lista Dwukierunkowa":
            ladny_string_listy = " <-> ".join(elementy_tekstowe)
        else:
            ladny_string_listy = " -> ".join(elementy_tekstowe)
    else:
        ladny_string_listy = "Lista jest pusta"

    label_wizualizacja.config(text=f"Bieżąca zawartość listy:\n{ladny_string_listy}")
    label_licznik.config(text=f"Liczba elementów: {moja_lista.count_elements()}")

    status_text = f"Ostatnia akcja: {operacja}"
    if wynik_operacji is not None:
        status_text += f" (Zwrócono z funkcji: {wynik_operacji})"
    label_status.config(text=status_text)


def klik_add_at_beginning():
    val = entry_value.get()
    if val:
        moja_lista.add_at_beginning(val)
        entry_value.delete(0, tk.END)
        odswiez_i_pokaz_liste(f"add_at_beginning('{val}')")


def klik_add_at_end():
    val = entry_value.get()
    if val:
        moja_lista.add_at_end(val)
        entry_value.delete(0, tk.END)
        odswiez_i_pokaz_liste(f"add_at_end('{val}')")


def klik_remove_from_beginning():
    wynik = moja_lista.remove_from_beginning()
    entry_value.delete(0, tk.END)
    odswiez_i_pokaz_liste("remove_from_beginning()", wynik)


def klik_remove_from_end():
    wynik = moja_lista.remove_from_end()
    entry_value.delete(0, tk.END)
    odswiez_i_pokaz_liste("remove_from_end()", wynik)


def klik_remove_value():
    val = entry_value.get()
    if val:
        wynik = moja_lista.remove_value(val)
        entry_value.delete(0, tk.END)
        odswiez_i_pokaz_liste(f"remove_value('{val}')", wynik)


def klik_find():
    val = entry_value.get()
    if val:
        wynik = moja_lista.find(val)
        entry_value.delete(0, tk.END)
        tekst_wezla = f"Obiekt Node z wartością '{wynik.value}'" if wynik else "None"
        odswiez_i_pokaz_liste(f"find('{val}')", tekst_wezla)


def klik_to_list():
    wynik_lista = moja_lista.to_list()
    entry_value.delete(0, tk.END)
    wartosci = [str(node.value) for node in wynik_lista]
    odswiez_i_pokaz_liste("to_list()", f"Python list: {wartosci}")


def klik_count_elements():
    wynik = moja_lista.count_elements()
    entry_value.delete(0, tk.END)
    odswiez_i_pokaz_liste("count_elements()", wynik)


def klik_to_list_reverse():
    if hasattr(moja_lista, 'to_list_reverse'):
        wynik_lista = moja_lista.to_list_reverse()
        entry_value.delete(0, tk.END)
        wartosci = [str(node.value) for node in wynik_lista]
        odswiez_i_pokaz_liste("to_list_reverse()", f"Python list (od tyłu): {wartosci}")


# Tworzenie okna głównego
app_window = tk.Tk()
app_window.title("List Visual Tester")
app_window.geometry("550x520")

# Element wyboru struktury (Lista rozwijana)
tk.Label(app_window, text="Wybierz strukturę danych:", font=("Arial", 10, "bold")).pack(pady=5)
combo_wybor = ttk.Combobox(app_window, values=["Lista Jednokierunkowa", "Lista Dwukierunkowa"], state="readonly",
                           width=25)
combo_wybor.set("Lista Jednokierunkowa")
combo_wybor.pack(pady=5)
combo_wybor.bind("<<ComboboxSelected>>", zmiana_struktury)

# Pole wejściowe
tk.Label(app_window, text="Wpisz wartość (argument 'value'):").pack(pady=5)
entry_value = tk.Entry(app_window, width=30)
entry_value.pack(pady=5)

# Panel przycisków
frame_przyciski = tk.Frame(app_window)
frame_przyciski.pack(pady=5)

tk.Button(frame_przyciski, text="add_at_beginning()", width=22, command=klik_add_at_beginning).grid(row=0, column=0,
                                                                                                    padx=5, pady=5)
tk.Button(frame_przyciski, text="add_at_end()", width=22, command=klik_add_at_end).grid(row=0, column=1, padx=5, pady=5)

tk.Button(frame_przyciski, text="remove_from_beginning()", width=22, command=klik_remove_from_beginning).grid(row=1,
                                                                                                              column=0,
                                                                                                              padx=5,
                                                                                                              pady=5)
tk.Button(frame_przyciski, text="remove_from_end()", width=22, command=klik_remove_from_end).grid(row=1, column=1,
                                                                                                  padx=5, pady=5)

tk.Button(frame_przyciski, text="remove_value()", width=22, command=klik_remove_value).grid(row=2, column=0, padx=5,
                                                                                            pady=5)
tk.Button(frame_przyciski, text="find()", width=22, command=klik_find).grid(row=2, column=1, padx=5, pady=5)

tk.Button(frame_przyciski, text="to_list()", width=22, command=klik_to_list).grid(row=3, column=0, padx=5, pady=5)
tk.Button(frame_przyciski, text="count_elements()", width=22, command=klik_count_elements).grid(row=3, column=1, padx=5,
                                                                                                pady=5)

btn_reverse = tk.Button(frame_przyciski, text="to_list_reverse()", width=46, command=klik_to_list_reverse,
                        state=tk.DISABLED)
btn_reverse.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

# Etykiety informacyjne i wizualizacja
label_licznik = tk.Label(app_window, text="Liczba elementów: 0", font=("Arial", 10))
label_licznik.pack(pady=5)

label_wizualizacja = tk.Label(app_window, text="Bieżąca zawartość listy:\nLista jest pusta", font=("Arial", 12, "bold"),
                              fg="green")
label_wizualizacja.pack(pady=10)

label_status = tk.Label(app_window, text="Ostatnia akcja: Brak działania", font=("Arial", 9, "italic"), fg="blue")
label_status.pack(pady=10)

app_window.mainloop()
