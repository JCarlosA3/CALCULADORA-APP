from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from math import sin, cos, tan, pi, e
import cmath

class FormaButton(Button):
    pass

class CalculadoraApp(App):
    def build(self):
        return Builder.load_file("calculadora.kv")

    def operacion(self, data):
        try:
            self.root.ids.entry.text = str(eval(data))  
        except Exception:
            self.root.ids.entry.text = "Error"

    def borrar_uno(self):
        self.root.ids.entry.text = self.root.ids.entry.text[:-1]  

    def cambiar_modo(self, modo):
        if modo == "basica":
            self.display_basic()
        elif modo == "cientifica":
            self.display_scientific()
        elif modo == "complejos":
            self.display_complex()

    def display_basic(self):
        container = self.root.ids.modo_container
        container.clear_widgets()  
        layout = BoxLayout(orientation='vertical', spacing=5)

        botones = [
            ["7", "8", "9", "AC"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "-"],
            [".", "0", "C", "*"],
            ["(", ")", "=", "/"]
        ]

        for fila in botones:
            row = BoxLayout(spacing=5)
            for texto in fila:
                if texto == "=":
                    row.add_widget(FormaButton(
                        text=texto, background_color='#F503F9',
                        on_press=lambda x: self.operacion(self.root.ids.entry.text)
                    ))
                elif texto == "AC":
                    row.add_widget(FormaButton(
                        text=texto, background_color='#DD0044',
                        on_press=lambda x: self.borrar_uno()
                    ))
                elif texto == "C":
                    row.add_widget(FormaButton(
                        text=texto, background_color=(1, 0, 0, 1),
                        on_press=lambda x: setattr(self.root.ids.entry, "text", "")
                    ))
                else:
                    row.add_widget(FormaButton(
                        text=texto,
                        on_press=lambda x, t=texto: setattr(self.root.ids.entry, "text", self.root.ids.entry.text + t)
                    ))
            layout.add_widget(row)
        container.add_widget(layout)

    def display_scientific(self):
        container = self.root.ids.modo_container
        container.clear_widgets()
        layout = BoxLayout(orientation='vertical', spacing=5)

        botones = [
            ["7", "8", "9", "AC"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "-"],
            [".", "0", "C", "*"],
            ["e", "pi", "sin(", "cos("],
            ["tan(", "(", ")", "="]
        ]

        for fila in botones:
            row = BoxLayout(spacing=5)
            for texto in fila:
                if texto == "=":
                    row.add_widget(FormaButton(
                        text=texto, background_color='#F503F9',
                        on_press=lambda x: self.operacion(self.root.ids.entry.text)
                    ))
                elif texto == "AC":
                    row.add_widget(FormaButton(
                        text=texto, background_color='#DD0044',
                        on_press=lambda x: self.borrar_uno()
                    ))
                elif texto == "C":
                    row.add_widget(FormaButton(
                        text=texto, background_color=(1, 0, 0, 1),
                        on_press=lambda x: setattr(self.root.ids.entry, "text", "")
                    ))
                elif texto in ["e", "pi"]:
                    row.add_widget(FormaButton(
                        text=texto,
                        on_press=lambda x, t=texto: setattr(self.root.ids.entry, "text", self.root.ids.entry.text + str(eval(t)))
                    ))
                else:
                    row.add_widget(FormaButton(
                        text=texto,
                        on_press=lambda x, t=texto: setattr(self.root.ids.entry, "text", self.root.ids.entry.text + t)
                    ))
            layout.add_widget(row)
        container.add_widget(layout)

    def display_complex(self):
        container = self.root.ids.modo_container
        container.clear_widgets()
        layout = BoxLayout(orientation='vertical', spacing=5)

        real1 = TextInput(input_filter="float", hint_text="Parte real 1")
        imag1 = TextInput(input_filter="float", hint_text="Parte imaginaria 1")
        real2 = TextInput(input_filter="float", hint_text="Parte real 2")
        imag2 = TextInput(input_filter="float", hint_text="Parte imaginaria 2")

        fila1 = BoxLayout(spacing=5)
        fila1.add_widget(real1)
        fila1.add_widget(imag1)
        layout.add_widget(fila1)

        fila2 = BoxLayout(spacing=5)
        fila2.add_widget(real2)
        fila2.add_widget(imag2)
        layout.add_widget(fila2)

        fila3 = BoxLayout(spacing=5)
        for operacion in ["Sumar", "Restar", "Multiplicar"]:
            fila3.add_widget(FormaButton(
                text=operacion,
                on_press=lambda x, op=operacion.lower(): self.calcular_complejos(op, real1, imag1, real2, imag2)
            ))
        layout.add_widget(fila3)

        container.add_widget(layout)



    def calcular_complejos(self, operacion, real1, imag1, real2, imag2):
        try:
            if not real1.text or not imag1.text or not real2.text or not imag2.text:
                self.root.ids.entry.text = "Error: Complete todos los campos."
                return

            real1_val = float(real1.text)
            imag1_val = float(imag1.text)
            real2_val = float(real2.text)
            imag2_val = float(imag2.text)

            n1 = complex(real1_val, imag1_val)
            n2 = complex(real2_val, imag2_val)

            if operacion == "sumar":
                res = n1 + n2
            elif operacion == "restar":
                res = n1 - n2
            elif operacion == "multiplicar":
                res = n1 * n2
            else:
                self.root.ids.entry.text = "Error: Operación desconocida."
                return

            self.root.ids.entry.text = str(res)

        except ValueError:
            self.root.ids.entry.text = "Error: Entradas no válidas."
        except Exception as e:
            self.root.ids.entry.text = f"Error: {str(e)}"

if __name__ == "__main__":
    CalculadoraApp().run()