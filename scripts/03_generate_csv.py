"""Generate the CSV files imported into Eramba (fictional company NordShop SARL)."""
import csv, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "import_csv"
D0, D1 = "2026-12-22", "2027-12-22"
RSSI, IT, AUD, DIR = "User-rssi", "User-resp.it", "User-auditeur", "User-direction"

def write(name, header, rows):
    for r in rows:
        assert len(r) == len(header), (name, len(r), len(header), r)
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(header); w.writerows(rows)
    print(name, len(rows))

# --- Users: local account = 0, so no password is stored in this file
S = "System Group - "
V_CTRL = S + "View Internal Controls and Audits, Maintenances and Issues"
V_POL, V_RISK, V_ASSET = S + "View Policies and Reviews", S + "View All Types of Risks and their Reviews", S + "View All Assets and their Reviews"
COM = "Comments and Attachments"
users = [
    ("Responsable", "SSI", "rssi", ["All but Settings"]),
    ("Responsable", "Informatique", "resp.it", [V_CTRL, V_POL, V_ASSET, COM]),
    ("Auditeur", "Interne", "auditeur", [V_CTRL, V_POL, V_RISK, COM]),
    ("Direction", "Générale", "direction", [V_CTRL, V_POL, V_RISK]),
]
write("01_utilisateurs.csv",
  ["Name","Surname","Email","Login Name","Password","Local Account","Main Portal","Online Assessment Portal","Account Reviews Portal","Awareness Portal","Policy Portal","Groups","Status","Allow APIs","User Account Template"],
  [[n, s, f"{l}@nordshop.example", l, "", 0, 1, 0, 0, 0, 1, "|".join(g), 1, 0, ""] for n, s, l, g in users])

# --- Policies
P = {
 1: ("POL-01 Politique de sécurité de l'information", "Cadre général de la sécurité et responsabilités.",
     ["La direction fixe les objectifs de sécurité et fournit les moyens nécessaires.", "Le RSSI pilote le SMSI et rend compte à la direction.", "Chaque employé suit une sensibilisation annuelle.", "Cette politique est revue au moins une fois par an."]),
 2: ("POL-02 Politique de contrôle d'accès", "Règles d'attribution, d'utilisation et de retrait des accès.",
     ["Chaque utilisateur possède un compte nominatif.", "Les droits suivent le principe du moindre privilège.", "L'authentification multifacteur est obligatoire pour les accès sensibles.", "Les droits sont revus chaque trimestre.", "Les accès sont retirés le jour du départ de l'employé."]),
 3: ("POL-03 Politique de sauvegarde et restauration", "Règles de sauvegarde des données et de test des restaurations.",
     ["Les données critiques sont sauvegardées chaque jour.", "Une copie est conservée hors ligne.", "Un test de restauration est réalisé chaque semestre."]),
 4: ("POL-04 Politique de gestion des incidents", "Détection, signalement et traitement des incidents.",
     ["Tout incident est signalé immédiatement au RSSI.", "Les incidents sont qualifiés, traités et documentés.", "Les journaux sont conservés et surveillés.", "Un retour d'expérience suit chaque incident majeur."]),
 5: ("POL-05 Politique de gestion des vulnérabilités", "Identification et correction des vulnérabilités techniques.",
     ["Un inventaire des systèmes est tenu à jour.", "Un correctif critique est appliqué sous 7 jours.", "Toute exception est justifiée et approuvée."]),
}
write("02_politiques.csv",
  ["Name","Description","Document Content","Content Editor Text","URL","GRC Contact","Policy Reviewer Contact","Tags","Published Date","Next Review Date","Policy Labels","Related Projects","Status","Document Type","Version","Policy Portal Permissions","Custom Roles","Related Documents"],
  [[n, d, 0, "<h3>Règles</h3><ul>" + "".join(f"<li>{x}</li>" for x in r) + "</ul>", "", RSSI, DIR, "", D0, D1, "", "", 1, "Policy", "1.0", "private", "", ""] for n, d, r in P.values()])

# --- Internal controls with their audit calendar (DD-MM)
Q = "15-01|15-04|15-07|15-10"
C = {
 1: ("C1 - MFA sur les accès sensibles", "Authentification multifacteur sur les comptes d'administration et l'accès aux données clients.", 2, Q, "Exporter la configuration MFA et la comparer à la liste des comptes sensibles.", "100 % des comptes sensibles ont la MFA active."),
 2: ("C2 - Revue des droits d'accès", "Revue trimestrielle des comptes et des droits avec les RH.", 2, Q, "Comparer les comptes actifs à la liste des employés fournie par les RH.", "Aucun compte actif pour un ancien employé."),
 3: ("C3 - Sauvegarde et test de restauration", "Sauvegarde quotidienne, copie hors ligne et test semestriel.", 3, "15-01|15-07", "Restaurer un échantillon de données et vérifier son intégrité.", "Restauration complète et données intègres."),
 4: ("C4 - Gestion des correctifs", "Application des correctifs de sécurité sur le site, les serveurs et les postes.", 5, "|".join(f"15-{m:02d}" for m in range(1, 13)), "Comparer les versions installées aux correctifs publiés.", "Aucun correctif critique en retard de plus de 7 jours."),
 5: ("C5 - Sensibilisation à l'hameçonnage", "Formation annuelle et simulation d'hameçonnage.", 1, "15-03", "Vérifier la participation et le résultat de la simulation.", "90 % des employés formés."),
 6: ("C6 - Journalisation et surveillance", "Centralisation des journaux et traitement des alertes.", 4, Q, "Contrôler un échantillon d'alertes et leur traitement.", "Toutes les alertes critiques sont traitées."),
 7: ("C7 - Procédure de réponse aux incidents", "Procédure documentée et exercice annuel.", 4, "15-06", "Examiner le compte rendu de l'exercice annuel.", "Exercice réalisé et actions suivies."),
}
write("03_controles.csv",
  ["Name","Description","Documentation URL","Status","Related Projects","Tags","GRC Contact","Control Operator Contact","Cost (OPEX)","Cost (CAPEX)","Resource Utilization","Related Policies","Audit Owner","Audit Evidence Owner","Audit Methodology","Audit Success Criteria","Audit Date","Maintenance Owner","Maintenance Task","Maintenance Date"],
  [[n, d, "", 4, "", "", RSSI, IT, "", "", "", P[p][0], AUD, IT, m, s, a, "", "", ""] for n, d, p, a, m, s in C.values()])

# --- Assets
BU = "NordShop - Informatique"
write("04_actifs.csv",
  ["Related Business Units","Name","Description","Label","Type","Potential Liabilities","Processes","Related Assets","Next Review Date","Asset Reviewer Contact","GRC Contact","Guardian","User"],
  [[BU, n, d, "", t, "", "", "", D1, IT, RSSI, "", ""] for n, d, t in [
    ("A1 - Base de données clients", "Données personnelles et commandes. Criticité : critique.", "Data Asset"),
    ("A2 - Site e-commerce", "Site de vente en ligne. Criticité : critique.", "Software"),
    ("A3 - Postes de travail", "Ordinateurs des employés. Criticité : moyenne.", "Hardware"),
    ("A4 - Sauvegardes", "Copies des données critiques. Criticité : élevée.", "Data Asset")]])

# --- Risks. Level codes given by the Eramba template: probability 1-5 = 1-5, impact 1-5 = 6-10; treatment 3 = Mitigate
A_N = {1: "A1 - Base de données clients", 2: "A2 - Site e-commerce", 3: "A3 - Postes de travail", 4: "A4 - Sauvegardes"}
R = {
 1: ("R1 - Vol de compte par hameçonnage et fuite de données clients", "Un employé donne son mot de passe sur un faux site et l'attaquant accède aux données clients.", [1], "Hameçonnage par courriel.", "Mot de passe seul, employés peu formés.", 4, 5, [1,2,5], [1,2], 2, 5),
 2: ("R2 - Rançongiciel bloquant l'activité", "Un logiciel malveillant chiffre le site et les postes et arrête les ventes.", [2,3], "Groupe criminel, pièce jointe piégée.", "Postes non à jour, sauvegardes non testées.", 3, 5, [3,4,7], [3,4,5], 2, 3),
 3: ("R3 - Exploitation d'une faille non corrigée du site", "Un attaquant utilise une vulnérabilité connue du site e-commerce.", [2], "Attaque automatisée depuis Internet.", "Correctifs appliqués en retard.", 4, 4, [4,6], [4,5], 2, 4),
 4: ("R4 - Accès conservé par un ancien employé", "Un compte non désactivé permet de consulter les données clients après un départ.", [1], "Ancien employé malveillant.", "Pas de lien entre les RH et l'informatique.", 3, 4, [2], [2], 1, 4),
 5: ("R5 - Sauvegarde inutilisable lors d'un incident", "La restauration échoue au moment où elle est nécessaire.", [4], "Panne ou erreur de manipulation.", "Restauration jamais testée.", 3, 4, [3], [3], 1, 4),
}
write("08_risques.csv",
  ["Name","Description","Risk GRC Contact","Risk Originator Contact","Tags","Next Review Date","Related Assets","Threat Tags","Threat Description","Vulnerabilities Tags","Vulnerabilities Description","Probabilité (Analysis)","Impact (Analysis)","Risk Treatment","Treatment: Internal Controls","Treatment: Policies","Treatment: Risk Exceptions","Treatment: Projects","Probabilité (Treatment)","Impact (Treatment)"],
  [[n, d, RSSI, IT, "", D1, "|".join(A_N[a] for a in ass), "", t, "", v, pi, ii + 5, 3, "|".join(C[c][0] for c in cs), "|".join(P[p][0] for p in ps), "", "", pr, ir + 5] for n, d, ass, t, v, pi, ii, cs, ps, pr, ir in R.values()])
ISO_R = {"5.15":[1], "5.18":[4], "5.26":[2], "6.3":[1], "8.5":[1], "8.8":[3], "8.13":[2,5], "8.15":[3], "8.16":[3], "8.24":[1]}

# --- ISO/IEC 27001:2022 Annex A selection: subjects reworded, not the text of the standard
ISO = [
 ("5","Mesures organisationnelles","5.15","Contrôle d'accès","Des règles d'accès aux informations sont définies et appliquées.",[1,2],[2]),
 ("5","Mesures organisationnelles","5.18","Droits d'accès","Les droits sont attribués, revus et retirés selon les règles.",[2],[2]),
 ("5","Mesures organisationnelles","5.26","Réponse aux incidents","Les incidents sont traités selon une procédure documentée.",[7],[4]),
 ("6","Mesures liées aux personnes","6.3","Sensibilisation et formation","Le personnel est sensibilisé et formé à la sécurité.",[5],[1]),
 ("8","Mesures technologiques","8.5","Authentification sécurisée","L'authentification est adaptée à la sensibilité des accès.",[1],[2]),
 ("8","Mesures technologiques","8.8","Vulnérabilités techniques","Les vulnérabilités sont suivies et corrigées.",[4],[5]),
 ("8","Mesures technologiques","8.13","Sauvegarde des informations","Les sauvegardes sont réalisées et testées.",[3],[3]),
 ("8","Mesures technologiques","8.15","Journalisation","Les événements importants sont enregistrés et protégés.",[6],[4]),
 ("8","Mesures technologiques","8.16","Activités de surveillance","Les comportements anormaux sont détectés et évalués.",[6],[4]),
 ("8","Mesures technologiques","8.24","Cryptographie","L'usage du chiffrement et la gestion des clés sont encadrés.",[],[]),
]
write("05_iso27001_exigences.csv",
  ["Chapter ID","Chapter Name","Chapter Description","Item ID","Item Name","Item Description","Item Additional Information"],
  [[c, cn, "", i, n, d, "Résumé pédagogique, voir la norme pour le texte officiel."] for c, cn, i, n, d, _, _ in ISO])
PKG = "ISO/IEC 27001:2022 - Annexe A (sélection)"
write("06_iso27001_analyse.csv",
  ["Compliance Package Name","Item ID","Compliance Strategy","Owner","Efficacy","Description","Findings","Internal Controls","Policies","Compliance Exception","Projects","Asset Risks","Third Party Risks","Business Risks","Liabilities","Assets"],
  [[PKG, i, 1 if cs else 3, RSSI, "", "Couvert par les contrôles liés." if cs else "Écart : aucun contrôle ni politique de chiffrement.", "", "|".join(C[c][0] for c in cs), "|".join(P[p][0] for p in ps), "", "", "|".join(R[r][0] for r in ISO_R[i]), "", "", "", ""] for _, _, i, _, _, cs, ps in ISO])

# --- Audit results (fictional scenario)
A = [(1, 2, "Conforme : MFA active sur tous les comptes sensibles."),
     (2, 1, "Non conforme : 2 comptes d'anciens employés encore actifs. Action : désactiver les comptes et lier RH et informatique."),
     (3, 2, "Conforme : restauration réussie, données intègres.")]
write("07_audits.csv",
  ["Internal Control","Audit Methodology","Audit Success Criteria","Audit Result","Audit Conclusion","Audit Owner","Audit Evidence Owner","Planned Start","Audit Start Date","Audit End Date"],
  [[C[c][0], C[c][4], C[c][5], r, t, AUD, IT, "2026-12-21", "2026-12-21", D0] for c, r, t in A])
