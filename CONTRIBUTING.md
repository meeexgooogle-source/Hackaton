# Beitrag zum Agent Battle Simulator

Vielen Dank für Ihr Interesse, zum **Agent Battle Simulator** beizutragen! Dieses Dokument soll Ihnen den Einstieg erleichtern.

## 1. Erste Schritte

### Entwicklungsumgebung einrichten

1.  **Repository klonen:**
    ```bash
    git clone https://github.com/meeexgooogle-source/Hackaton.git
    cd Hackaton
    ```

2.  **Abhängigkeiten installieren:**
    Das Projekt verwendet Python 3.8+. Alle notwendigen Abhängigkeiten sind in der `requirements.txt` zusammengefasst.
    ```bash
    pip3 install -r requirements.txt
    ```

3.  **Projekt starten:**
    Testen Sie, ob alles funktioniert, indem Sie die Hilfe aufrufen:
    ```bash
    python3 agentbattle.py --help
    ```

## 2. Modulstruktur

Das Projekt ist in mehrere Hauptkomponenten unterteilt:

| Verzeichnis/Datei | Beschreibung |
| :--- | :--- |
| `agentbattle.py` | Haupt-CLI-Einstiegspunkt (Click-App). |
| `game_engine.py` | Die Kernlogik für Runden, Aktionen und Agenten-Status. |
| `battle_sim.py` | Logik für die Simulation von Kämpfen und Turnieren. |
| `agents.py` | Definition der Agenten-Klasse und ihrer Basis-Fähigkeiten. |
| `cline_integration/` | Enthält die Logik für die Cline-spezifischen Features (Dashboard, League). |
| `meta_therapist/` | Enthält die Logik für den Meta-Therapeuten und die Interventions-Logik. |
| `echomancer/` | Enthält die Logik für die Battle Poetry und Voice-Synthesis. |
| `life_coach_404/` | Enthält die Logik für die Multi-Agent-Coaches. |

## 3. Pull Request Richtlinien

Bitte stellen Sie sicher, dass Ihr Pull Request (PR) die folgenden Kriterien erfüllt:

*   **Ein Thema pro PR:** Jeder PR sollte sich auf eine einzelne Funktion, einen Fehlerbehebung oder eine Verbesserung konzentrieren.
*   **Klarer Commit-Verlauf:** Verwenden Sie aussagekräftige Commit-Nachrichten. Wir empfehlen das **Conventional Commits** Format (z. B. `feat: Neue Aktion hinzugefügt`, `fix: Fehler in der Kampfberechnung behoben`).
*   **Tests:** Wenn möglich, fügen Sie Tests für neue Funktionen oder Fehlerbehebungen hinzu.
*   **Dokumentation:** Aktualisieren Sie die `README.md` oder andere relevante Dokumentationsdateien, falls Ihre Änderung dies erfordert.

## 4. Wie man eine neue Funktion hinzufügt (Beispiel)

### Eine neue Agenten-Aktion hinzufügen

1.  Öffnen Sie die Datei `actions.py`.
2.  Definieren Sie eine neue Funktion, die die Logik der Aktion implementiert.
3.  Fügen Sie die neue Aktion in die Liste der verfügbaren Aktionen in `actions.py` ein.
4.  Stellen Sie sicher, dass die Aktion mit dem `game_engine.py` und den Agenten-Status (Stamina, Health) interagiert.

Wir freuen uns auf Ihre Beiträge!
