import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Nolasa sakārtotos tīkla datus.
dati = pd.read_csv("tirs.csv")

# Izvēlas mērķa kolonnu, kuru modelis prognozēs.
mērķis = dati["Action"]

# Izmanto tikai skaitliskās kolonnas kā modeļa ievades datus.
ievades_dati = dati.drop(columns=["Action"]).select_dtypes(include="number")

# Sadalām datus treniņa un testa daļā.
X_train, X_test, y_train, y_test = train_test_split(
    ievades_dati,
    mērķis,
    test_size=0.2,
    random_state=42,
    stratify=mērķis
)

# Izveido un apmāca nejaušo koku modeli.
modelis = RandomForestClassifier(random_state=42, n_estimators=100)
modelis.fit(X_train, y_train)

# Aprēķina modeļa precizitāti testa datos.
prognozes = modelis.predict(X_test)
modeļa_precizitāte = accuracy_score(y_test, prognozes)

# Aprēķina bāzes līniju, vienmēr izvēloties biežāko atbildi.
biežākā_atbilde = y_train.mode()[0]
bāzes_prognozes = [biežākā_atbilde] * len(y_test)
bāzes_precizitāte = accuracy_score(y_test, bāzes_prognozes)

print("Modeļa precizitāte:", round(modeļa_precizitāte, 4))
print("Bāzes līnijas precizitāte:", round(bāzes_precizitāte, 4))

if modeļa_precizitāte > bāzes_precizitāte:
    print("Modelis pārspēj bāzes līniju.")
else:
    print("Modelis nepārspēj bāzes līniju.")
