# Projet 2 - Maîtrise de la plateforme Eramba

Audit des SI et Management de la SSI, Pr. A. ZOUHAIR, FST Tanger, Master M2, 2026/2027

**Authors:** BAZZA MOHAMED AMINE, HAMMAM KARMAS

## The project

Eramba is a **GRC** platform (gouvernance, risques, conformité). It keeps a company's security
rules, risks, controls and audits in one place and links them together.

We installed Eramba Community 3.32.3 and configured it for **NordShop SARL**, a fictional online
shop in Tangier, using ISO/IEC 27001:2022 as the reference. All company data and audit results
are fictional.

## Deliverables

The full details are in these two documents (in French):

| Document | Contents |
|---|---|
| Rapport de configuration ([PDF](livrables/Rapport_configuration_Eramba.pdf), [Word](livrables/Rapport_configuration_Eramba.docx)) | What was configured, results, gaps and limits |
| Guide d'administration ([PDF](livrables/Guide_administration_Eramba.pdf), [Word](livrables/Guide_administration_Eramba.docx)) | How to use, back up and maintain the platform |

## How it works

```
Exigence ISO 27001 ----> Contrôle <---- Risque ----> Actif
                            |
                +-----------+-----------+
                v                       v
            Politique                 Audit
```

A **control** reduces a **risk** to an **asset**, applies a **policy** and helps meet an
**ISO requirement**. An **audit** checks that the control really works.

Eramba runs in Docker, inside an Ubuntu 24.04 virtual machine (VMware).

## What was done

| Task | Result |
|---|---|
| 1. Installation | 7 Docker containers, HTTPS access |
| 2. Utilisateurs | 4 accounts with limited rights, plus the administrator |
| 3. Politiques | 5 security policies |
| 4. Risques | 4 assets and 5 risks, scored probability x impact (1 to 25) |
| 5. Contrôles | 7 controls |
| 6. Conformité | 10 ISO 27001 measures, 9 of them covered by a control |
| 7. Audits | 3 recorded, 28 planned for 2027 |
| 8. Tableau de bord | Risk matrix and compliance chart |

All five risks start in the red zone (12 to 20). After the controls, three are orange and two are
green (4 to 10).

![Matrice des risques](screenshots/20_tableau_de_bord_matrice.jpg)

## Key result

The audit of control C2 (access rights review) failed: two former employees still had active
accounts. Eramba automatically raised an alert on everything that depends on C2: risks R1 and R4,
and ISO requirements 5.15 and 5.18.

![Alerte sur les risques](screenshots/18_alerte_sur_risques.jpg)

A second gap was left on purpose: measure 8.24 (cryptography) has no control, so it is marked
"Not Compliant".

## Repository

| Folder | Contents |
|---|---|
| [livrables/](livrables/) | The two documents |
| [screenshots/](screenshots/) | 24 screenshots of the platform |
| [scripts/](scripts/) | Installation, data generation, backup and restore test |
| [import_csv/](import_csv/) | Data imported into Eramba ([description](donnees_projet.md)) |
| [preuves/](preuves/) | Evidence of the installation |
