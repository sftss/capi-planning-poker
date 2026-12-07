"""Tests : export final, sauvegarde café et reprise (US-05, CU-01 ext. 2b et 4a)"""

import json

import pytest

from capi.backlog import Backlog, Feature
from capi.game import Game
from capi.persistence import SaveError, export_results, game_to_state, load_game, save_game
from capi.rules import MedianRule

BACKLOG = Backlog(
    projet="Bibliothèque en ligne",
    fonctionnalites=(
        Feature("F1", "Rechercher un livre par titre"),
        Feature("F2", "Emprunter un livre disponible"),
        Feature("F3", "Recevoir un rappel avant la date de retour"),
    ),
)


def play_round(game, cards):
    """Fait voter chaque joueur dans l'ordre, puis révèle les cartes"""
    for player, card in zip(game.players, cards):
        game.cast_vote(player, card)
    game.reveal()


def game_with_f1_estimated():
    """Partie en règle médiane : F1 validée à 5, F2 en cours, tout le monde joue café"""
    game = Game(["Alice", "Bob", "Chloé"], BACKLOG, MedianRule())
    play_round(game, ["5", "5", "5"])
    game.decide()
    game.next_feature()
    play_round(game, ["café", "café", "café"])
    return game


def test_sauvegarde_puis_chargement_retrouve_le_meme_etat(tmp_path):
    # Préparer
    game = game_with_f1_estimated()
    path = tmp_path / "sauvegarde.json"
    # Agir
    save_game(game, path)
    loaded = load_game(path)
    # Vérifier : joueurs, règle, backlog, estimations, fonctionnalité courante
    assert loaded.players == ("Alice", "Bob", "Chloé")
    assert loaded.rule.name == "mediane"
    assert loaded.backlog == BACKLOG
    assert loaded.estimates == {"F1": "5"}
    assert loaded.current_feature.id == "F2"
    assert game_to_state(loaded) == game_to_state(game)


def test_reprise_continue_la_partie_ou_elle_s_etait_arretee(tmp_path):
    # Préparer
    path = tmp_path / "sauvegarde.json"
    save_game(game_with_f1_estimated(), path)
    game = load_game(path)
    # Agir : F2 au tour 1 sans unanimité, puis médiane au tour 2
    play_round(game, ["3", "5", "8"])
    assert not game.decide().validated
    game.start_next_round()
    play_round(game, ["3", "5", "8"])
    decision = game.decide()
    # Vérifier
    assert decision.value == "5"
    assert game.estimates == {"F1": "5", "F2": "5"}


def test_export_contient_chaque_fonctionnalite_sa_difficulte_et_la_regle():
    # Préparer
    game = game_with_f1_estimated()
    # Agir
    export = export_results(game)
    # Vérifier
    assert export == {
        "projet": "Bibliothèque en ligne",
        "regle": "mediane",
        "fonctionnalites": [
            {"id": "F1", "titre": "Rechercher un livre par titre", "difficulte": "5"},
            {"id": "F2", "titre": "Emprunter un livre disponible", "difficulte": None},
            {"id": "F3", "titre": "Recevoir un rappel avant la date de retour", "difficulte": None},
        ],
    }


@pytest.mark.parametrize(
    "contenu",
    [
        "pas du json",
        "[]",
        '{"version": 99}',
    ],
)
def test_sauvegarde_illisible_refusee(tmp_path, contenu):
    # Préparer
    path = tmp_path / "sauvegarde.json"
    path.write_text(contenu, encoding="utf-8")
    # Agir / Vérifier
    with pytest.raises(SaveError):
        load_game(path)


@pytest.mark.parametrize(
    "champ, valeur",
    [
        ("regle", "majorite"),
        ("joueurs", ["Alice"]),
        ("estimations", {"F9": "5"}),
        ("estimations", {"F1": "?"}),
        ("fonctionnalite_courante", "F9"),
        ("backlog", {"projet": "X", "fonctionnalites": []}),
    ],
)
def test_sauvegarde_incoherente_refusee(tmp_path, champ, valeur):
    # Préparer : une sauvegarde valide dont on abîme un seul champ
    state = game_to_state(game_with_f1_estimated())
    state[champ] = valeur
    path = tmp_path / "sauvegarde.json"
    path.write_text(json.dumps(state), encoding="utf-8")
    # Agir / Vérifier
    with pytest.raises(SaveError):
        load_game(path)


def test_sauvegarde_absente_refusee(tmp_path):
    with pytest.raises(SaveError):
        load_game(tmp_path / "absente.json")
