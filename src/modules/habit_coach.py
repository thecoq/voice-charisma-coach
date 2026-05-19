"""
Module de coaching des habitudes - Routine quotidienne et suivi des habitudes
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import random


class HabitStatus(Enum):
    """Statut d'une habitude"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    SKIPPED = "skipped"
    MISSED = "missed"


@dataclass
class MicroGoal:
    """Micro-objectif quotidien"""
    id: str
    title: str
    description: str
    duration_minutes: int
    category: str
    completed: bool = False
    streak_count: int = 0


@dataclass
class DailyRoutine:
    """Routine quotidienne"""
    date: datetime
    goals: List[MicroGoal]
    total_duration_minutes: int
    completed_count: int = 0
    status: HabitStatus = HabitStatus.NOT_STARTED
    notes: str = ""


@dataclass
class UserHabits:
    """Profil des habitudes de l'utilisateur"""
    preferred_practice_time: str = "morning"  # morning, afternoon, evening
    available_minutes_per_day: int = 10
    current_streak: int = 0
    longest_streak: int = 0
    total_sessions: int = 0
    missed_days: int = 0
    last_practice_date: Optional[datetime] = None
    completion_rate: float = 0.0  # 0-100


class HabitCoach:
    """
    Coach IA pour créer et maintenir une routine quotidienne réaliste.
    
    Fonctionnalités:
    - Micro-objectifs
    - Rappels intelligents
    - Adaptation automatique
    - Gestion de la charge
    - Renforcement positif
    - Anti-abandon
    """
    
    def __init__(self):
        self.user_habits = UserHabits()
        self.routine_history: List[DailyRoutine] = []
        self.current_routine: Optional[DailyRoutine] = None
        
        # Bibliothèque d'exercices par catégorie
        self.exercise_library = {
            "diction": [
                {"title": "Virelangues", "duration": 3, "description": "Répéter des virelangues"},
                {"title": "Articulation", "duration": 2, "description": "Sur-articuler chaque syllabe"},
            ],
            "respiration": [
                {"title": "Respiration 4-4-6", "duration": 3, "description": "Inspire 4s, retiens 4s, expire 6s"},
                {"title": "Souffle contrôlé", "duration": 2, "description": "Expirer lentement sur un 'sss'"},
            ],
            "projection": [
                {"title": "Projection avant", "duration": 3, "description": "Projeter la voix vers l'avant"},
                {"title": "Volume constant", "duration": 2, "description": "Maintenir un volume stable"},
            ],
            "confiance": [
                {"title": "Posture puissante", "duration": 2, "description": "Adopter une posture ouverte"},
                {"title": "Affirmations", "duration": 2, "description": "Répéter des phrases positives"},
            ],
            "eloquence": [
                {"title": "Lecture expressive", "duration": 5, "description": "Lire avec variation d'intonation"},
                {"title": "Improvisation", "duration": 3, "description": "Parler 1 minute sans préparation"},
            ],
        }
    
    def create_daily_routine(self, 
                             available_minutes: int,
                             focus_areas: List[str],
                             energy_level: str = "normal") -> DailyRoutine:
        """
        Crée une routine quotidienne adaptée.
        
        Args:
            available_minutes: Temps disponible en minutes
            focus_areas: Domaines à travailler (diction, projection, etc.)
            energy_level: Niveau d'énergie (low, normal, high)
            
        Returns:
            DailyRoutine avec des micro-objectifs adaptés
        """
        # Ajuster selon le niveau d'énergie
        if energy_level == "low":
            available_minutes = min(available_minutes, 5)
            goals_count = 2
        elif energy_level == "high":
            available_minutes = min(available_minutes + 2, 15)
            goals_count = 4
        else:
            goals_count = 3
        
        # Créer des micro-objectifs
        goals = []
        remaining_minutes = available_minutes
        
        for i, area in enumerate(focus_areas[:goals_count]):
            if remaining_minutes <= 0:
                break
                
            exercises = self.exercise_library.get(area, self.exercise_library["diction"])
            exercise = random.choice(exercises)
            
            duration = min(exercise["duration"], remaining_minutes)
            
            goal = MicroGoal(
                id=f"goal_{datetime.now().strftime('%Y%m%d')}_{i}",
                title=exercise["title"],
                description=exercise["description"],
                duration_minutes=duration,
                category=area
            )
            goals.append(goal)
            remaining_minutes -= duration
        
        # Ajouter un exercice de respiration si temps restant
        if remaining_minutes >= 2 and not any(g.category == "respiration" for g in goals):
            breathing_exercise = random.choice(self.exercise_library["respiration"])
            goals.append(MicroGoal(
                id=f"goal_{datetime.now().strftime('%Y%m%d')}_breath",
                title=breathing_exercise["title"],
                description=breathing_exercise["description"],
                duration_minutes=min(2, remaining_minutes),
                category="respiration"
            ))
        
        total_duration = sum(g.duration_minutes for g in goals)
        
        routine = DailyRoutine(
            date=datetime.now(),
            goals=goals,
            total_duration_minutes=total_duration
        )
        
        self.current_routine = routine
        return routine
    
    def complete_goal(self, goal_id: str) -> bool:
        """
        Marque un objectif comme complété.
        
        Args:
            goal_id: ID de l'objectif
            
        Returns:
            True si réussi, False si l'objectif n'existe pas
        """
        if not self.current_routine:
            return False
        
        for goal in self.current_routine.goals:
            if goal.id == goal_id and not goal.completed:
                goal.completed = True
                goal.streak_count += 1
                self.current_routine.completed_count += 1
                
                # Vérifier si la routine est complète
                if self.current_routine.completed_count == len(self.current_routine.goals):
                    self._complete_routine()
                
                return True
        
        return False
    
    def _complete_routine(self):
        """Marque la routine comme complétée et met à jour les statistiques"""
        if not self.current_routine:
            return
        
        self.current_routine.status = HabitStatus.COMPLETED
        
        # Mettre à jour les habitudes
        today = datetime.now().date()
        
        if self.user_habits.last_practice_date:
            last_date = self.user_habits.last_practice_date.date()
            days_diff = (today - last_date).days
            
            if days_diff == 1:
                # Jour consécutif
                self.user_habits.current_streak += 1
            elif days_diff > 1:
                # Streak brisé
                self.user_habits.missed_days += 1
                self.user_habits.current_streak = 1
        else:
            # Première session
            self.user_habits.current_streak = 1
        
        # Mettre à jour le plus long streak
        if self.user_habits.current_streak > self.user_habits.longest_streak:
            self.user_habits.longest_streak = self.user_habits.current_streak
        
        self.user_habits.total_sessions += 1
        self.user_habits.last_practice_date = datetime.now()
        
        # Calculer le taux de completion
        total_possible = self.user_habits.total_sessions + self.user_habits.missed_days
        if total_possible > 0:
            self.user_habits.completion_rate = (
                self.user_habits.total_sessions / total_possible * 100
            )
        
        # Sauvegarder dans l'historique
        self.routine_history.append(self.current_routine)
        self.current_routine = None
    
    def skip_routine(self, reason: str = ""):
        """Saute la routine du jour"""
        if not self.current_routine:
            return
        
        self.current_routine.status = HabitStatus.SKIPPED
        self.current_routine.notes = reason
        self.routine_history.append(self.current_routine)
        self.current_routine = None
        
        # Ne pas pénaliser le streak pour un skip occasionnel
        # Mais enregistrer pour l'adaptation future
    
    def get_adaptive_recommendation(self) -> Dict[str, Any]:
        """
        Génère une recommandation adaptative basée sur les performances.
        
        Returns:
            Recommandation avec ajustements suggérés
        """
        recommendation = {
            "message": "",
            "suggested_duration": self.user_habits.available_minutes_per_day,
            "suggested_time": self.user_habits.preferred_practice_time,
            "focus_areas": [],
            "encouragement": ""
        }
        
        # Analyser les performances récentes
        recent_routines = self.routine_history[-7:]  # 7 derniers jours
        
        if not recent_routines:
            recommendation["message"] = "Commencez doucement avec 5 minutes par jour."
            recommendation["suggested_duration"] = 5
            recommendation["encouragement"] = "Chaque petit pas compte !"
            return recommendation
        
        completed_count = sum(1 for r in recent_routines if r.status == HabitStatus.COMPLETED)
        completion_rate = completed_count / len(recent_routines) * 100
        
        # Adapter la durée
        if completion_rate >= 80:
            recommendation["message"] = "Excellent ! Vous pouvez augmenter légèrement la durée."
            recommendation["suggested_duration"] = min(
                self.user_habits.available_minutes_per_day + 2,
                15
            )
            recommendation["encouragement"] = "Votre régularité porte ses fruits !"
        elif completion_rate >= 50:
            recommendation["message"] = "Bon travail ! Maintenez ce rythme."
            recommendation["encouragement"] = "La clé est la constance, pas la perfection."
        else:
            recommendation["message"] = "Réduisons la durée pour faciliter la régularité."
            recommendation["suggested_duration"] = max(
                self.user_habits.available_minutes_per_day - 2,
                3
            )
            recommendation["encouragement"] = "Mieux vaut 3 minutes tous les jours que 30 minutes une fois par semaine."
        
        # Identifier les domaines à renforcer
        category_completions = {}
        for routine in recent_routines:
            for goal in routine.goals:
                if goal.category not in category_completions:
                    category_completions[goal.category] = {"completed": 0, "total": 0}
                category_completions[goal.category]["total"] += 1
                if goal.completed:
                    category_completions[goal.category]["completed"] += 1
        
        # Trouver les domaines avec faible taux de completion
        weak_areas = [
            cat for cat, stats in category_completions.items()
            if stats["total"] > 0 and stats["completed"] / stats["total"] < 0.7
        ]
        
        if weak_areas:
            recommendation["focus_areas"] = weak_areas[:2]
        else:
            # Proposer de nouveaux défis
            recommendation["focus_areas"] = ["eloquence", "confiance"]
        
        return recommendation
    
    def get_motivational_message(self, context: str = "") -> str:
        """
        Génère un message motivant adapté au contexte.
        
        Args:
            context: Contexte actuel (missed_3_days, low_confidence, great_progress, etc.)
            
        Returns:
            Message motivant
        """
        messages = {
            "missed_3_days": [
                "Revenir après une pause, c'est déjà une victoire. On reprend ensemble ?",
                "Trois jours sans pratique ? C'est l'occasion parfaite pour recommencer fresh !",
                "Les meilleurs ont tous connu des pauses. L'important, c'est de reprendre."
            ],
            "low_confidence": [
                "Votre voix mérite d'être entendue. Chaque pratique vous rapproche de votre objectif.",
                "La confiance se construit séance après séance. Vous êtes sur la bonne voie.",
                "Rappelez-vous : même 5 minutes de pratique font une différence."
            ],
            "great_progress": [
                "Félicitations ! Vos progrès sont remarquables. Continuez ainsi !",
                "Regardez le chemin parcouru ! Votre dedication porte ses fruits.",
                "Vous inspirez ! Gardez ce momentum incroyable."
            ],
            "daily_reminder": [
                "Petite session du jour : 5 minutes pour transformer votre voix.",
                "Votre futur vous remerciera pour ces quelques minutes de pratique.",
                "Prêt(e) à investir en vous aujourd'hui ?"
            ],
            "default": [
                "Chaque jour est une nouvelle opportunité de progresser.",
                "Votre voix est unique. Prenons soin d'elle ensemble.",
                "La régularité bat toujours l'intensité. Jour après jour."
            ]
        }
        
        context_messages = messages.get(context, messages["default"])
        return random.choice(context_messages)
    
    def check_missed_days(self) -> int:
        """
        Vérifie le nombre de jours manqués consécutifs.
        
        Returns:
            Nombre de jours manqués
        """
        if not self.user_habits.last_practice_date:
            return 0
        
        today = datetime.now().date()
        last_date = self.user_habits.last_practice_date.date()
        days_diff = (today - last_date).days
        
        return max(0, days_diff - 1)  # -1 car on ne compte pas aujourd'hui
    
    def get_streak_info(self) -> Dict[str, Any]:
        """
        Retourne les informations sur le streak actuel.
        
        Returns:
            Informations détaillées sur le streak
        """
        return {
            "current_streak": self.user_habits.current_streak,
            "longest_streak": self.user_habits.longest_streak,
            "total_sessions": self.user_habits.total_sessions,
            "completion_rate": round(self.user_habits.completion_rate, 1),
            "last_practice": self.user_habits.last_practice_date.isoformat() if self.user_habits.last_practice_date else None
        }
