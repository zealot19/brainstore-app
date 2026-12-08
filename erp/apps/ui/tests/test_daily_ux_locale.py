import pytest
from apps.ui import i18n


@pytest.mark.parametrize('fr,en', [
    ("Cette demande a déjà été utilisée avec d'autres informations. Vérifiez les règlements avant de réessayer.", 'This request was already used with different details. Check payments before trying again.'),
    ('Réessayer', 'Retry'),
    ('Chargement…', 'Loading…'),
    ('Action impossible (500)', 'Action failed (500)'),
    ('Serveur injoignable. Vérifiez la connexion puis réessayez.', 'Server unavailable. Check the connection, then try again.'),
    ('Tâches en arrière-plan', 'Background jobs'),
    ('Les 100 dernières tâches de la société', "The company's latest 100 jobs"),
    ('Sauvegarde en attente · consulter les tâches en arrière-plan', 'Backup queued · view background jobs'),
    ('Balance âgée', 'Aged balances'),
    ('Non échu', 'Current'),
    ('Confirmer l\'import', 'Confirm import'),
    ('Traçabilité financière', 'Financial traceability'),
    ('Mouvement pour BANK-123', 'Movement for BANK-123'),
    ('Ligne CSV invalide : 7', 'Invalid CSV row: 7'),
    ('Calcul indisponible. Les totaux affichés doivent être vérifiés.', 'Calculation unavailable. Verify the displayed totals.'),
    ('Réponse indisponible. Vérifiez le résultat de l’action avant de réessayer.', 'Response unavailable. Check the result of the action before trying again.'),
])
def test_daily_workflow_labels_and_retry_guidance(fr, en):
    assert i18n.catalog('en')(fr) == en
