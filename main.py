"""Jeu du pendu en français, version graphique (Kivy) pour Android et PC.

Les mots et les dessins viennent de pendu.py (la version terminal).
"""

import random
import string

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label

from pendu import DESSINS, ERREURS_MAX, MOTS

VERT = (0.2, 0.7, 0.3, 1)
ROUGE = (0.8, 0.25, 0.25, 1)
NEUTRE = (0.25, 0.4, 0.75, 1)


class PenduJeu(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=dp(12), spacing=dp(8), **kwargs)

        self.add_widget(Label(text="Jeu du pendu", font_size=sp(28), bold=True,
                              size_hint_y=None, height=dp(50)))

        # Dessin ASCII : police à chasse fixe fournie avec Kivy
        self.dessin = Label(font_name="RobotoMono-Regular", font_size=sp(20),
                            halign="left", size_hint_y=0.32)
        self.add_widget(self.dessin)

        self.mot_label = Label(font_size=sp(30), bold=True, size_hint_y=None, height=dp(56))
        self.add_widget(self.mot_label)

        self.info = Label(font_size=sp(16), halign="center", valign="middle",
                          size_hint_y=None, height=dp(70))
        self.info.bind(size=lambda w, s: setattr(w, "text_size", s))
        self.add_widget(self.info)

        self.clavier = GridLayout(cols=7, spacing=dp(4), size_hint_y=0.35)
        self.boutons = {}
        for lettre in string.ascii_lowercase:
            bouton = Button(text=lettre.upper(), font_size=sp(20), bold=True,
                            background_normal="", background_color=NEUTRE)
            bouton.bind(on_release=lambda b, l=lettre: self.proposer(l))
            self.boutons[lettre] = bouton
            self.clavier.add_widget(bouton)
        self.add_widget(self.clavier)

        self.rejouer = Button(text="Rejouer", font_size=sp(20), size_hint_y=None,
                              height=dp(56), background_normal="",
                              background_color=VERT)
        self.rejouer.bind(on_release=lambda b: self.nouvelle_partie())
        self.add_widget(self.rejouer)

        self.nouvelle_partie()

    def nouvelle_partie(self):
        self.mot = random.choice(MOTS)
        self.trouvees = set()
        self.proposees = set()
        self.erreurs = 0
        self.finie = False
        for bouton in self.boutons.values():
            bouton.disabled = False
            bouton.background_color = NEUTRE
        self.rejouer.opacity = 0
        self.rejouer.disabled = True
        self.message = "Touche une lettre pour commencer."
        self.rafraichir()

    def rafraichir(self):
        self.dessin.text = DESSINS[self.erreurs].strip("\n")
        if self.finie:
            mot_affiche = " ".join(self.mot.upper())
        else:
            mot_affiche = " ".join(l.upper() if l in self.trouvees else "_" for l in self.mot)
        self.mot_label.text = mot_affiche
        lettres = ", ".join(sorted(self.proposees)).upper() or "aucune"
        self.info.text = (f"{self.message}\nErreurs : {self.erreurs}/{ERREURS_MAX}"
                          f"   ·   Lettres proposées : {lettres}")

    def proposer(self, lettre):
        if self.finie or lettre in self.proposees:
            return
        self.proposees.add(lettre)
        bouton = self.boutons[lettre]

        if lettre in self.mot:
            self.trouvees.add(lettre)
            bouton.background_color = VERT
            self.message = f"Bien vu, la lettre « {lettre.upper()} » est dans le mot !"
        else:
            self.erreurs += 1
            bouton.background_color = ROUGE
            self.message = f"Raté, pas de « {lettre.upper()} » dans le mot."
        bouton.disabled = True

        if set(self.mot) <= self.trouvees:
            self.terminer(f"Bravo, tu as gagné ! Le mot était bien « {self.mot.upper()} ».")
        elif self.erreurs >= ERREURS_MAX:
            self.terminer(f"Perdu ! Le mot était « {self.mot.upper()} ».")
        else:
            self.rafraichir()

    def terminer(self, message):
        self.finie = True
        self.message = message
        for bouton in self.boutons.values():
            bouton.disabled = True
        self.rejouer.opacity = 1
        self.rejouer.disabled = False
        self.rafraichir()


class PenduApp(App):
    title = "Pendu"

    def build(self):
        Window.clearcolor = (0.08, 0.09, 0.12, 1)
        return PenduJeu()


if __name__ == "__main__":
    PenduApp().run()
