# Données du projet - Entreprise fictive « NordShop SARL »

> Entreprise, personnes, évaluations et résultats **fictifs**, créés pour le projet.
> État : données **saisies** dans Eramba le 22/12/2026.

## 1. Contexte

NordShop SARL est une boutique en ligne fictive de Tanger (60 employés). Elle traite des
données clients et des commandes. La direction veut un SMSI aligné sur ISO/IEC 27001:2022.

**Périmètre :** site e-commerce, base clients, postes de travail, sauvegardes, hébergement cloud.

## 2. Utilisateurs et groupes

| Utilisateur | Rôle | Groupe | Droits |
|---|---|---|---|
| `rssi` | RSSI | All but Settings | Tout gérer, sauf les paramètres |
| `resp.it` | Responsable informatique | Groupes « View » : contrôles et audits, politiques, actifs ; Comments and Attachments | Consulter, commenter, joindre des preuves |
| `auditeur` | Auditeur interne | Groupes « View » : contrôles et audits, politiques, risques ; Comments and Attachments | Consulter, commenter, joindre des preuves |
| `direction` | Direction générale | Groupes « View » : contrôles et audits, politiques, risques | Lecture seule |

Principes : **moindre privilège** et **séparation des tâches** (l'auditeur n'audite pas ses propres contrôles).

## 3. Politiques de sécurité

| Réf. | Politique | Règles principales |
|---|---|---|
| POL-01 | Sécurité de l'information | Objectifs, responsabilités, revue annuelle par la direction |
| POL-02 | Contrôle d'accès | Compte nominatif, MFA, moindre privilège, revue trimestrielle |
| POL-03 | Sauvegarde et restauration | Sauvegarde quotidienne, copie hors ligne, test semestriel |
| POL-04 | Gestion des incidents | Signaler immédiatement, qualifier, traiter, tirer les leçons |
| POL-05 | Gestion des vulnérabilités | Correctif critique sous 7 jours, inventaire, suivi des exceptions |

## 4. Actifs

| Réf. | Actif | Propriétaire | Criticité |
|---|---|---|---|
| A1 | Base de données clients | Responsable informatique | Critique |
| A2 | Site e-commerce | Responsable informatique | Critique |
| A3 | Postes de travail | Responsable informatique | Moyenne |
| A4 | Sauvegardes | Responsable informatique | Élevée |

## 5. Contrôles

| Réf. | Contrôle | Politique | Fréquence d'audit | Preuve attendue |
|---|---|---|---|---|
| C1 | MFA sur les accès sensibles | POL-02 | Trimestrielle | Export de la configuration MFA |
| C2 | Revue des droits d'accès | POL-02 | Trimestrielle | Liste des comptes revue et signée |
| C3 | Sauvegarde et test de restauration | POL-03 | Semestrielle | Rapport de restauration |
| C4 | Gestion des correctifs | POL-05 | Mensuelle | Rapport de mise à jour |
| C5 | Sensibilisation à l'hameçonnage | POL-01 | Annuelle | Feuille de présence, résultats du test |
| C6 | Journalisation et surveillance | POL-04 | Trimestrielle | Extrait de journaux, alertes traitées |
| C7 | Procédure de réponse aux incidents | POL-04 | Annuelle | Compte rendu d'exercice |

## 6. Risques

Score = probabilité x impact, de 1 à 5 chacun.
Faible : 1-5, moyen : 6-11, élevé : 12-25.
Méthode Eramba utilisée : « Single Matrix - Multiplication ».

| Réf. | Risque | Actif | P | I | Inhérent | Contrôles | P rés. | I rés. | Résiduel | Traitement |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Vol de compte par hameçonnage, puis fuite de données clients | A1 | 4 | 5 | 20 élevé | C1, C2, C5 | 2 | 5 | 10 moyen | Réduire |
| R2 | Rançongiciel bloquant l'activité | A2, A3 | 3 | 5 | 15 élevé | C3, C4, C7 | 2 | 3 | 6 moyen | Réduire |
| R3 | Exploitation d'une faille non corrigée du site | A2 | 4 | 4 | 16 élevé | C4, C6 | 2 | 4 | 8 moyen | Réduire |
| R4 | Accès conservé par un ancien employé | A1 | 3 | 4 | 12 élevé | C2 | 1 | 4 | 4 faible | Réduire |
| R5 | Sauvegarde inutilisable lors d'un incident | A4 | 3 | 4 | 12 élevé | C3 | 1 | 4 | 4 faible | Réduire |

## 7. Liens avec ISO/IEC 27001:2022 (Annexe A)

| Exigence | Sujet | Contrôles |
|---|---|---|
| 5.15 | Contrôle d'accès | C1, C2 |
| 5.18 | Droits d'accès | C2 |
| 5.26 | Réponse aux incidents | C7 |
| 6.3 | Sensibilisation et formation | C5 |
| 8.5 | Authentification sécurisée | C1 |
| 8.8 | Vulnérabilités techniques | C4 |
| 8.13 | Sauvegarde | C3 |
| 8.15 | Journalisation | C6 |
| 8.16 | Surveillance | C6 |
| 8.24 | Cryptographie | **Aucun : écart à traiter** |

L'écart 8.24 est volontaire : il montre comment la plateforme fait apparaître une non-conformité.
Il s'agit d'une sélection de 10 mesures, pas des 93 de l'Annexe A.

## 8. Scénario d'audit (fictif)

| Contrôle | Résultat | Constat | Action corrective |
|---|---|---|---|
| C1 | Conforme | MFA active sur les comptes d'administration | - |
| C2 | **Non conforme** | 2 comptes d'anciens employés encore actifs | Désactiver les comptes, lier RH et informatique |
| C3 | Conforme | Restauration réussie | - |
