import pandas as pd

# Nolasa sākotnējos tīkla datus no CSV faila.
dati = pd.read_csv("dati/firewall.csv")

print("Rindu skaits sākumā:", len(dati))

# Noņem liekus tukšumus kolonnu nosaukumos, lai tās varētu droši izmantot.
dati.columns = dati.columns.str.strip()

# Sakārto prognozējamo Action kolonnu kā tekstu.
dati["Action"] = dati["Action"].astype(str).str.strip().str.lower()

# Noņem rindas, kurām nav prognozējamās vērtības.
dati = dati.dropna(subset=["Action"])

# Noņem pilnībā vienādas rindas, lai dublikāti neietekmētu modeli.
dati = dati.drop_duplicates()

# Nosaka kolonnas, kurās jābūt skaitļiem.
skaitlu_kolonnas = [
    "Source Port",
    "Destination Port",
    "NAT Source Port",
    "NAT Destination Port",
    "Bytes",
    "Bytes Sent",
    "Bytes Received",
    "Packets",
    "Elapsed Time (sec)",
    "pkts_sent",
    "pkts_received"
]

# Pārveido skaitliskās kolonnas par skaitļiem.
for kolonna in skaitlu_kolonnas:
    if kolonna in dati.columns:
        dati[kolonna] = pd.to_numeric(dati[kolonna], errors="coerce")

# Trūkstošās skaitliskās vērtības aizvieto ar attiecīgās kolonnas mediānu.
for kolonna in skaitlu_kolonnas:
    if kolonna in dati.columns:
        dati[kolonna] = dati[kolonna].fillna(dati[kolonna].median())

# Saglabā sakārtotos datus jaunā failā, nemainot oriģinālo failu.
dati.to_csv("tirs.csv", index=False)

print("Rindu skaits beigās:", len(dati))
print("Fails tirs.csv ir izveidots.")
