# VoiceCharisma Coach - Architecture Technique

## Vue d'ensemble

VoiceCharisma Coach est une application IA de coaching vocal conçue pour améliorer la diction, la voix, l'éloquence et les habitudes quotidiennes.

## Structure du projet

```
voice-charisma-coach/
├── src/
│   ├── __init__.py              # Package principal
│   ├── core/                    # Moteurs principaux
│   │   ├── __init__.py
│   │   ├── scoring_engine.py    # Attribution de scores explicables
│   │   └── journal_engine.py    # Journal quotidien
│   ├── modules/                 # Modules fonctionnels
│   │   ├── __init__.py
│   │   ├── voice_coach.py       # Analyse audio et exercices
│   │   └── habit_coach.py       # Routine et suivi des habitudes
│   ├── ui/                      # Interface utilisateur (à implémenter)
│   ├── utils/                   # Utilitaires
│   └── data/                    # Gestion des données
├── tests/
│   ├── __init__.py
│   └── test_voice_charisma.py   # Tests unitaires
├── requirements.txt
└── README.md
```

## Modules principaux

### 1. VoiceCoach (`src/modules/voice_coach.py`)

**Rôle**: Analyser l'audio et améliorer la qualité de la voix et de la diction.

**Fonctionnalités**:
- Analyse de diction
- Analyse du débit (mots par minute)
- Analyse des pauses
- Analyse de l'intonation
- Analyse du volume
- Détection de tics verbaux
- Exercices de projection

**Classes principales**:
- `VoiceCoach`: Classe principale d'analyse
- `VoiceMetrics`: Données structurées des métriques
- `Exercise`: Définition d'un exercice
- `VoiceAnalysisResult`: Résultat complet d'analyse

### 2. HabitCoach (`src/modules/habit_coach.py`)

**Rôle**: Créer une routine quotidienne réaliste et durable.

**Fonctionnalités**:
- Micro-objectifs (3-10 minutes)
- Rappels intelligents
- Adaptation automatique selon les performances
- Gestion de la charge (énergie low/normal/high)
- Renforcement positif
- Anti-abandon

**Classes principales**:
- `HabitCoach`: Gestionnaire de routine
- `DailyRoutine`: Routine du jour
- `MicroGoal`: Objectif individuel
- `UserHabits`: Profil des habitudes

### 3. ScoringEngine (`src/core/scoring_engine.py`)

**Rôle**: Attribuer des scores explicables et suivables.

**Dimensions** (échelle 0-100):
- Diction (20%)
- Voice Stability (15%)
- Speech Rate (15%)
- Pause Control (15%)
- Confidence (15%)
- Habit Adherence (20%)

**Caractéristiques**:
- Chaque score inclut une explication textuelle
- Signaux observés listés
- Action recommandée fournie
- Tendance calculée (improving/stable/declining)

### 4. JournalEngine (`src/core/journal_engine.py`)

**Rôle**: Conserver un journal quotidien pour le suivi.

**Champs enregistrés**:
- date, session_id, exercise_type
- duration_minutes, user_feedback
- audio_metrics, score_before, score_after
- next_recommendation, mood, context

**Fonctionnalités**:
- Export JSON
- Résumé de progression (7 jours, 30 jours)
- Calcul du streak hebdomadaire
- Suppression de données (privacy)

## Flux de données typique

```
1. Utilisateur enregistre un audio
        ↓
2. VoiceCoach.analyze_audio() → VoiceMetrics
        ↓
3. ScoringEngine.calculate_score() → OverallScore
        ↓
4. JournalEngine.log_session() → JournalEntry
        ↓
5. HabitCoach.create_daily_routine() → DailyRoutine
        ↓
6. Feedback affiché à l'utilisateur
```

## Principes de conception

### Privacy by Design
- Consentement explicite avant collecte
- Suppression facile des données
- Stockage minimal par défaut
- Audio storage optionnel

### Explicabilité
- Chaque score accompagné d'une explication
- Signaux observés listés
- Actions recommandées concrètes

### Progressivité
- Exercices courts (3-10 minutes)
- Difficulté adaptative
- Focus sur la régularité vs intensité

### Motivation positive
- Feedback constructif
- Celebration des progrès
- Messages adaptés au contexte

## MVP Scope

### Must Have (implémenté)
- ✅ Onboarding (structure prête)
- ✅ Audio recording (interface prête)
- ✅ Basic voice analysis
- ✅ Daily plan generation
- ✅ Habit tracking
- ✅ Journal
- ✅ Consent and deletion (structure)

### Nice to Have (futur)
- ⬜ Leaderboard
- ⬜ Group challenges
- ⬜ Weekly reports
- ⬜ Coach avatar
- ⬜ Voice practice games

## Extension future

### UI Components (à implémenter)
- Breathing triangle animé
- Speech rate graph temps réel
- Voice waveform avec level meter
- Progress dashboard
- Share card generator

### Intégrations possibles
- Whisper pour transcription
- Librosa pour analyse spectrale avancée
- Modèles ML personnalisés pour métriques
- Backend API pour synchronisation cloud

## Tests

Exécuter les tests:
```bash
python3 -m unittest tests.test_voice_charisma -v
```

14 tests couvrent:
- VoiceCoach (4 tests)
- HabitCoach (4 tests)
- ScoringEngine (3 tests)
- JournalEngine (3 tests)
