from flask import Flask, render_template, request

app = Flask(__name__)

formations = [
    {
        "id": 1,
        "titre": "Développement Web Full Stack",
        "duree": "6 mois",
        "niveau": "Débutant",
        "technos": ["HTML", "CSS", "JavaScript", "Python", "Django"]
    },
    {
        "id": 2,
        "titre": "DevOps & Cloud Computing",
        "duree": "4 mois",
        "niveau": "Intermédiaire",
        "technos": ["Docker", "Kubernetes", "AWS", "CI/CD", "Linux"]
    },
    {
        "id": 3,
        "titre": "Data Science & Machine Learning",
        "duree": "5 mois",
        "niveau": "Intermédiaire",
        "technos": ["Python", "Pandas", "Scikit-learn", "TensorFlow"]
    },
    {
        "id": 4,
        "titre": "Cybersécurité",
        "duree": "3 mois",
        "niveau": "Avancé",
        "technos": ["Réseaux", "Cryptographie", "Ethical Hacking", "SIEM"]
    },
    {
        "id": 5,
        "titre": "Développement Mobile",
        "duree": "4 mois",
        "niveau": "Intermédiaire",
        "technos": ["Flutter", "React Native", "Android", "iOS"]
    },
]

@app.route("/")
def accueil():
    return render_template("index.html", formations=formations)

@app.route("/formations")
def liste_formations():
    return render_template("formations.html", formations=formations)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=False)
