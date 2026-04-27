from flask import Flask, render_template
import random

app = Flask(__name__)

# Karazana trano
maisons = ["Villa", "Appartement", "Studio", "Bungalow"]

# Taux réel (probabilité de clic)
taux_reels = [0.3, 0.8, 0.2, 0.4]  # Appartement no tsara indrindra

class IAEpsGreedy:
    def __init__(self, epsilon):
        self.epsilon = epsilon
        self.nb_fois = [0, 0, 0, 0]
        self.somme_clics = [0, 0, 0, 0]
        self.taux = [0, 0, 0, 0]

    def meilleur(self):
        return self.taux.index(max(self.taux))

    def choisir(self):
        if random.random() < self.epsilon:
            return random.randint(0, 3)  # exploration
        else:
            return self.meilleur()  # exploitation

    def apprendre(self, choix, clic):
        self.nb_fois[choix] += 1
        self.somme_clics[choix] += clic

        # mise à jour du taux estimé
        self.taux[choix] = self.somme_clics[choix] / self.nb_fois[choix]


@app.route('/')
def index():
    resultats = []

    for epsilon in [0.0, 0.05, 0.1, 0.2, 0.5]:
        ia = IAEpsGreedy(epsilon)

        for _ in range(1000):
            choix = ia.choisir()
            clic = 1 if random.random() < taux_reels[choix] else 0
            ia.apprendre(choix, clic)

        resultats.append({
            'epsilon': epsilon,
            'taux_appartement': ia.nb_fois[1] / 10,
            'clics': sum(ia.somme_clics) / 10
        })

    return render_template('index.html', resultats=resultats)


if __name__ == '__main__':
    app.run(debug=True)