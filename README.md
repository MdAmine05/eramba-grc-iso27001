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

**Example:** an employee could give their password to a fake website (risk R1). Multi-factor
authentication (C1), access reviews (C2) and training (C5) reduce this risk. The access control
policy (POL-02) requires C1 and C2, and they help meet ISO measure 5.15.

Eramba runs in Docker, inside an Ubuntu 24.04 virtual machine (VMware):

```
Browser --HTTPS 8443--> public_proxy --> eramba --> mysql (data)
                                           |------> redis (cache)
                        cron, triggers_caddy, mcp_server (support services)
```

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

| Risk | Before | Controls | After |
|---|---|---|---|
| R1 Stolen account and customer data leak | 20 | C1, C2, C5 | 10 |
| R2 Ransomware stops the business | 15 | C3, C4, C7 | 6 |
| R3 Unpatched flaw in the website | 16 | C4, C6 | 8 |
| R4 Former employee keeps access | 12 | C2 | 4 |
| R5 Backup does not work when needed | 12 | C3 | 4 |

![Matrice des risques](screenshots/20_tableau_de_bord_matrice.jpg)

## Key result

The audit of control C2 (access rights review) failed: two former employees still had active
accounts. Eramba automatically raised an alert on everything that depends on C2: risks R1 and R4,
and ISO requirements 5.15 and 5.18.

![Alerte sur les risques](screenshots/18_alerte_sur_risques.jpg)

A second gap was left on purpose: measure 8.24 (cryptography) has no control, so it is marked
"Not Compliant".

## Run it

In the Ubuntu VM where Eramba is installed:

```bash
bash ~/06_demarrer_eramba.sh
```

The [script](scripts/06_demarrer_eramba.sh) starts the containers, updates the address if the VM's
IP has changed, waits for the login page and prints the URL to open. Backups are made with
[04_sauvegarde.sh](scripts/04_sauvegarde.sh) and checked with
[05_test_restauration.sh](scripts/05_test_restauration.sh).

## Limits

- 10 of the 93 Annex A measures are covered: this is a demonstration, not a certification.
- Probability and impact are our own estimates; Eramba only calculates the score.
- The Community edition has a limited dashboard.

## Repository

| Folder | Contents |
|---|---|
| [livrables/](livrables/) | The two documents |
| [screenshots/](screenshots/) | 26 screenshots of the platform |
| [scripts/](scripts/) | Installation, start, data generation, backup and restore test |
| [import_csv/](import_csv/) | Data imported into Eramba ([description](donnees_projet.md)) |
| [preuves/](preuves/) | Evidence of the installation |
