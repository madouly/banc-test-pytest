
import os
import subprocess

# CHEMINS DES FICHIERS

# Emplacement du fichier Python
FICHIER_TEST = os.path.abspath(__file__)

# Dossier qui contient le fichier Python
DOSSIER_TESTS = os.path.dirname(FICHIER_TEST)

# Dossier principal du banc de test
DOSSIER_BANC = os.path.dirname(DOSSIER_TESTS)

# Dossier des journaux
DOSSIER_LOGS = os.path.join(DOSSIER_BANC, "logs")

# Script Shell à tester
SCRIPT = os.path.join(DOSSIER_BANC, "services", "allumage_capteur.sh")

# Chemins des logs - un log par test
LOG_STATUS = os.path.join(DOSSIER_LOGS, "test_status_apres_start.log")
LOG_BIDULE = os.path.join(DOSSIER_LOGS, "test_bidule_retourne_1.log")
LOG_START = os.path.join(DOSSIER_LOGS, "test_start_retourne_0.log")


# 1. PREPARATION DU JOURNAL
def preparer_log(fichier_log):

    os.makedirs(DOSSIER_LOGS, exist_ok=True)

    if os.path.exists(fichier_log):
        os.remove(fichier_log)


# 2. EXECUTION D'UNE COMMANDE
def executer_commande(commande, fichier_log):

    variables = os.environ.copy()
    variables["LOG_CAPTEUR"] = fichier_log

    resultat = subprocess.run(
        [SCRIPT, commande],
        env=variables,
        capture_output=True,
        text=True
    )

    return resultat


# 3. ARRET DU SERVICE
def arreter_service(fichier_log):

    resultat = executer_commande("stop", fichier_log)
    return resultat


# TEST 1 : VERIFIER LE STATUT APRES DEMARRAGE
def test_status_apres_start():

    preparer_log(LOG_STATUS)

    # Arreter le service avant le test
    resultat_stop = arreter_service(LOG_STATUS)
    assert resultat_stop.returncode == 0

    try:
        # Demarrer le service
        resultat_start = executer_commande("start", LOG_STATUS)
        assert resultat_start.returncode == 0

        # Verifier le statut
        resultat_status = executer_commande("status", LOG_STATUS)
        assert resultat_status.stdout.strip() == "service demarre"

    finally:
        # Arreter le service apres le test
        resultat_stop = arreter_service(LOG_STATUS)
        assert resultat_stop.returncode == 0


# TEST 2 : VERIFIER BIDULE
def test_bidule_retourne_1():

    preparer_log(LOG_BIDULE)

    resultat = executer_commande("bidule", LOG_BIDULE)

    assert resultat.returncode == 1
    assert resultat.stdout.strip() == "usage: allumage_capteur.sh start, stop ou status"


# TEST 3 : VERIFIER STATUT STOP
def test_start_retourne_0():

    preparer_log(LOG_START)

    # Arreter le service avant le test
    resultat_stop = arreter_service(LOG_START)
    assert resultat_stop.returncode == 0

    try:
        # Demarrer le service
        resultat_start = executer_commande("start", LOG_START)
        assert resultat_start.returncode == 0

    finally:
        # Arreter le service apres le test
        resultat_stop = arreter_service(LOG_START)
        assert resultat_stop.returncode == 0

    # Verifier le statut apres arret
    resultat_status = executer_commande("status", LOG_START)
    assert resultat_status.stdout.strip() == "service arrete"
