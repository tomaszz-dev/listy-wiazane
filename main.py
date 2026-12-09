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






# --- UPROSZCZONY INTERFEJS TKINTER  --- BY GEMINI

moja_lista = SinglyLinkedList()


def odswiez_i_pokaz_liste(operacja="", wynik_operacji=None):
    """Funkcja generuje tekstowy opis i odświeża interfejs."""

    # TUTAJ przechodzimy przez węzły listy od head do tail, aby wyciągnąć czytelne wartości tekstowe
    elementy_tekstowe = []
    aktualny_wezel = moja_lista.head
    while aktualny_wezel is not None:
        elementy_tekstowe.append(str(aktualny_wezel.value))
        aktualny_wezel = aktualny_wezel.next_node

    # TUTAJ łączymy elementy strzałkami, tworząc ładną reprezentację graficzną (np. 1 -> 2 -> 3)
    if elementy_tekstowe:
        ladny_string_listy = " -> ".join(elementy_tekstowe)
    else:
        ladny_string_listy = "Lista jest pusta"

    # TUTAJ aktualizujemy główny napis na ekranie, który pokazuje bieżącą strukturę
    label_wizualizacja.config(text=f"Bieżąca zawartość listy:\n{ladny_string_listy}")

    # TUTAJ aktualizujemy licznik elementów na podstawie Twojej metody count_elements()
    label_licznik.config(text=f"Liczba elementów: {moja_lista.count_elements()}")

    # TUTAJ przygotowujemy informację o ostatnio wykonanej akcji dla dolnego komunikatu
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
        # Zamieniamy obiekt Node na czytelny tekst dla użytkownika
        tekst_wezla = f"Obiekt Node z wartością '{wynik.value}'" if wynik else "None"
        odswiez_i_pokaz_liste(f"find('{val}')", tekst_wezla)


def klik_to_list():
    wynik_lista = moja_lista.to_list()
    entry_value.delete(0, tk.END)
    # Wyciągamy wartości z obiektów Node zwróconych przez Twoją metodę to_list()
    wartosci = [str(node.value) for node in wynik_lista]
    odswiez_i_pokaz_liste("to_list()", f"Python list: {wartosci}")


def klik_count_elements():
    wynik = moja_lista.count_elements()
    entry_value.delete(0, tk.END)
    odswiez_i_pokaz_liste("count_elements()", wynik)


# Budowa struktury okna aplikacji
app_window = tk.Tk()
app_window.title("SinglyLinkedList Visual Tester")
app_window.geometry("550x450")

tk.Label(app_window, text="Wpisz wartość (argument 'value'):").pack(pady=5)
entry_value = tk.Entry(app_window, width=30)
entry_value.pack(pady=5)

frame_przyciski = tk.Frame(app_window)
frame_przyciski.pack(pady=5)

tk.Button(frame_przyciski, text="add_at_beginning()", width=22, command=klik_add_at_beginning).grid(row=0, column=0, padx=5, pady=5)
tk.Button(frame_przyciski, text="add_at_end()", width=22, command=klik_add_at_end).grid(row=0, column=1, padx=5, pady=5)

tk.Button(frame_przyciski, text="remove_from_beginning()", width=22, command=klik_remove_from_beginning).grid(row=1, column=0, padx=5, pady=5)
tk.Button(frame_przyciski, text="remove_from_end()", width=22, command=klik_remove_from_end).grid(row=1, column=1, padx=5, pady=5)

tk.Button(frame_przyciski, text="remove_value()", width=22, command=klik_remove_value).grid(row=2, column=0, padx=5, pady=5)
tk.Button(frame_przyciski, text="find()", width=22, command=klik_find).grid(row=2, column=1, padx=5, pady=5)

tk.Button(frame_przyciski, text="to_list()", width=22, command=klik_to_list).grid(row=3, column=0, padx=5, pady=5)
tk.Button(frame_przyciski, text="count_elements()", width=22, command=klik_count_elements).grid(row=3, column=1, padx=5, pady=5)

# --- TUTAJ są elementy graficzne, w których program na bieżąco ładnie wyświetla stany i listy ---
label_licznik = tk.Label(app_window, text="Liczba elementów: 0", font=("Arial", 10))
label_licznik.pack(pady=5)

label_wizualizacja = tk.Label(app_window, text="Bieżąca zawartość listy:\nLista jest pusta", font=("Arial", 12, "bold"), fg="green")
label_wizualizacja.pack(pady=10)

label_status = tk.Label(app_window, text="Ostatnia akcja: Brak działania", font=("Arial", 9, "italic"), fg="blue")
label_status.pack(pady=10)

app_window.mainloop()