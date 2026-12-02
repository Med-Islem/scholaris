-- Scholaris database schema (SQLite).
-- Dates and times are stored as ISO 8601 text, e.g. '2026-12-02T14:30:00'.
-- Booleans are stored as integers: 0 = false, 1 = true.

CREATE TABLE IF NOT EXISTS utilisateur (
    id_user            INTEGER PRIMARY KEY AUTOINCREMENT,
    nom                TEXT    NOT NULL,
    prenom             TEXT    NOT NULL,
    role               TEXT    NOT NULL CHECK (role IN ('enseignant', 'etudiant')),
    login              TEXT    NOT NULL UNIQUE,
    mot_de_passe_hash  TEXT    NOT NULL,
    sel                TEXT    NOT NULL,
    echecs_connexion   INTEGER NOT NULL DEFAULT 0,
    verrouille_jusqua  TEXT,
    code_recuperation_hash TEXT
);

CREATE TABLE IF NOT EXISTS cours (
    id_cours          INTEGER PRIMARY KEY AUTOINCREMENT,
    titre             TEXT    NOT NULL,
    description       TEXT    NOT NULL,
    id_enseignant     INTEGER NOT NULL REFERENCES utilisateur(id_user),
    fichier           TEXT    NOT NULL,
    date_publication  TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS inscription (
    id_etudiant       INTEGER NOT NULL REFERENCES utilisateur(id_user),
    id_cours          INTEGER NOT NULL REFERENCES cours(id_cours) ON DELETE CASCADE,
    date_inscription  TEXT    NOT NULL,
    PRIMARY KEY (id_etudiant, id_cours)
);

CREATE TABLE IF NOT EXISTS consigne (
    id_consigne  INTEGER PRIMARY KEY AUTOINCREMENT,
    id_cours     INTEGER NOT NULL REFERENCES cours(id_cours) ON DELETE CASCADE,
    titre        TEXT    NOT NULL,
    enonce       TEXT    NOT NULL CHECK (length(enonce) <= 2000),
    date_limite  TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS devoir (
    id_devoir    INTEGER PRIMARY KEY AUTOINCREMENT,
    id_cours     INTEGER NOT NULL REFERENCES cours(id_cours) ON DELETE CASCADE,
    id_etudiant  INTEGER NOT NULL REFERENCES utilisateur(id_user),
    id_consigne  INTEGER NOT NULL REFERENCES consigne(id_consigne) ON DELETE CASCADE,
    fichier      TEXT    NOT NULL,
    note         REAL    CHECK (note IS NULL OR (note >= 0 AND note <= 20)),
    date_depot   TEXT    NOT NULL,
    en_retard    INTEGER NOT NULL DEFAULT 0 CHECK (en_retard IN (0, 1)),
    UNIQUE (id_consigne, id_etudiant)
);

CREATE TABLE IF NOT EXISTS notification (
    id_notif    INTEGER PRIMARY KEY AUTOINCREMENT,
    id_user     INTEGER NOT NULL REFERENCES utilisateur(id_user) ON DELETE CASCADE,
    message     TEXT    NOT NULL,
    date_notif  TEXT    NOT NULL,
    lue         INTEGER NOT NULL DEFAULT 0 CHECK (lue IN (0, 1))
);

CREATE TABLE IF NOT EXISTS message (
    id_message       INTEGER PRIMARY KEY AUTOINCREMENT,
    id_expediteur    INTEGER NOT NULL REFERENCES utilisateur(id_user),
    id_destinataire  INTEGER NOT NULL REFERENCES utilisateur(id_user),
    contenu          TEXT    NOT NULL CHECK (length(contenu) <= 2000),
    date_envoi       TEXT    NOT NULL,
    lu               INTEGER NOT NULL DEFAULT 0 CHECK (lu IN (0, 1)),
    CHECK (id_expediteur <> id_destinataire)
);

CREATE INDEX IF NOT EXISTS idx_cours_enseignant ON cours(id_enseignant);
CREATE INDEX IF NOT EXISTS idx_consigne_cours   ON consigne(id_cours);
CREATE INDEX IF NOT EXISTS idx_devoir_cours     ON devoir(id_cours);
CREATE INDEX IF NOT EXISTS idx_notif_user       ON notification(id_user, lue);