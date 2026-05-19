"""
Moteur de journal - Conservation du journal quotidien pour le suivi
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from datetime import datetime
import json


@dataclass
class JournalEntry:
    """Entrée de journal pour une session"""
    date: str
    session_id: str
    exercise_type: str
    duration_minutes: int
    user_feedback: str = ""
    audio_metrics: Dict[str, Any] = field(default_factory=dict)
    score_before: float = 0.0
    score_after: float = 0.0
    next_recommendation: str = ""
    mood: str = ""  # optional: energetic, tired, nervous, confident
    context: str = ""  # optional: morning_routine, before_meeting, etc.


class JournalEngine:
    """
    Moteur de journal pour conserver un suivi quotidien utile.
    
    Champs:
    - date
    - session_id
    - exercise_type
    - duration_minutes
    - user_feedback
    - audio_metrics
    - score_before
    - score_after
    - next_recommendation
    """
    
    def __init__(self, storage_path: Optional[str] = None):
        self.entries: List[JournalEntry] = []
        self.storage_path = storage_path
    
    def log_session(
        self,
        session_id: str,
        exercise_type: str,
        duration_minutes: int,
        audio_metrics: Dict[str, Any],
        score_before: float,
        score_after: float,
        user_feedback: str = "",
        next_recommendation: str = "",
        mood: str = "",
        context: str = ""
    ) -> JournalEntry:
        """
        Enregistre une session dans le journal.
        
        Args:
            session_id: ID unique de la session
            exercise_type: Type d'exercice (diction, projection, etc.)
            duration_minutes: Durée de la session
            audio_metrics: Métriques audio de la session
            score_before: Score avant la session
            score_after: Score après la session
            user_feedback: Feedback optionnel de l'utilisateur
            next_recommendation: Recommandation pour la prochaine session
            mood: Humeur de l'utilisateur
            context: Contexte de la pratique
            
        Returns:
            JournalEntry créée
        """
        entry = JournalEntry(
            date=datetime.now().isoformat(),
            session_id=session_id,
            exercise_type=exercise_type,
            duration_minutes=duration_minutes,
            user_feedback=user_feedback,
            audio_metrics=audio_metrics,
            score_before=score_before,
            score_after=score_after,
            next_recommendation=next_recommendation,
            mood=mood,
            context=context
        )
        
        self.entries.append(entry)
        
        # Sauvegarde automatique si path défini
        if self.storage_path:
            self.save()
        
        return entry
    
    def get_entries_by_date_range(
        self,
        start_date: datetime,
        end_date: datetime
    ) -> List[JournalEntry]:
        """
        Récupère les entrées dans une plage de dates.
        
        Args:
            start_date: Date de début
            end_date: Date de fin
            
        Returns:
            Liste des entrées filtrées
        """
        filtered = []
        for entry in self.entries:
            entry_date = datetime.fromisoformat(entry.date)
            if start_date <= entry_date <= end_date:
                filtered.append(entry)
        return filtered
    
    def get_entries_by_exercise_type(self, exercise_type: str) -> List[JournalEntry]:
        """
        Récupère les entrées par type d'exercice.
        
        Args:
            exercise_type: Type d'exercice à filtrer
            
        Returns:
            Liste des entrées correspondantes
        """
        return [e for e in self.entries if e.exercise_type == exercise_type]
    
    def get_progress_summary(self, days: int = 7) -> Dict[str, Any]:
        """
        Génère un résumé de progression sur N jours.
        
        Args:
            days: Nombre de jours à analyser
            
        Returns:
            Résumé statistique
        """
        cutoff = datetime.now().timestamp() - (days * 24 * 60 * 60)
        recent_entries = [
            e for e in self.entries
            if datetime.fromisoformat(e.date).timestamp() >= cutoff
        ]
        
        if not recent_entries:
            return {
                "period_days": days,
                "total_sessions": 0,
                "message": "Aucune session récente"
            }
        
        # Calculs statistiques
        total_duration = sum(e.duration_minutes for e in recent_entries)
        avg_duration = total_duration / len(recent_entries)
        
        scores_before = [e.score_before for e in recent_entries if e.score_before > 0]
        scores_after = [e.score_after for e in recent_entries if e.score_after > 0]
        
        avg_improvement = 0
        if scores_before and scores_after and len(scores_before) == len(scores_after):
            improvements = [after - before for before, after in zip(scores_before, scores_after)]
            avg_improvement = sum(improvements) / len(improvements)
        
        # Répartition par type d'exercice
        exercise_counts = {}
        for entry in recent_entries:
            exercise_counts[entry.exercise_type] = exercise_counts.get(entry.exercise_type, 0) + 1
        
        # Feedback moyen
        feedback_keywords = []
        for entry in recent_entries:
            if entry.user_feedback:
                feedback_keywords.append(entry.user_feedback[:50])
        
        return {
            "period_days": days,
            "total_sessions": len(recent_entries),
            "total_duration_minutes": total_duration,
            "average_duration_minutes": round(avg_duration, 1),
            "average_score_before": round(sum(scores_before) / len(scores_before), 1) if scores_before else 0,
            "average_score_after": round(sum(scores_after) / len(scores_after), 1) if scores_after else 0,
            "average_improvement": round(avg_improvement, 2),
            "exercise_distribution": exercise_counts,
            "recent_feedback": feedback_keywords[:3],
            "trend": "improving" if avg_improvement > 0 else "stable" if avg_improvement == 0 else "declining"
        }
    
    def get_weekly_streak(self) -> int:
        """
        Calcule le nombre de semaines consécutives avec au moins une session.
        
        Returns:
            Nombre de semaines de streak
        """
        if not self.entries:
            return 0
        
        # Trier par date
        sorted_entries = sorted(self.entries, key=lambda e: e.date, reverse=True)
        
        weeks_with_sessions = set()
        for entry in sorted_entries:
            entry_date = datetime.fromisoformat(entry.date)
            iso_calendar = entry_date.isocalendar()
            week_key = f"{iso_calendar[0]}-W{iso_calendar[1]:02d}"
            weeks_with_sessions.add(week_key)
        
        # Vérifier la continuité
        current_week = datetime.now().isocalendar()
        current_week_key = f"{current_week[0]}-W{current_week[1]:02d}"
        
        streak = 0
        from datetime import timedelta
        
        check_date = datetime.now()
        while True:
            iso_cal = check_date.isocalendar()
            week_key = f"{iso_cal[0]}-W{iso_cal[1]:02d}"
            
            if week_key in weeks_with_sessions:
                streak += 1
                check_date -= timedelta(days=7)
            else:
                break
        
        return streak
    
    def export_to_json(self, include_audio_metrics: bool = True) -> str:
        """
        Exporte le journal en JSON.
        
        Args:
            include_audio_metrics: Inclure ou non les métriques audio
            
        Returns:
            JSON string
        """
        data = []
        for entry in self.entries:
            entry_dict = {
                "date": entry.date,
                "session_id": entry.session_id,
                "exercise_type": entry.exercise_type,
                "duration_minutes": entry.duration_minutes,
                "user_feedback": entry.user_feedback,
                "score_before": entry.score_before,
                "score_after": entry.score_after,
                "next_recommendation": entry.next_recommendation,
                "mood": entry.mood,
                "context": entry.context
            }
            
            if include_audio_metrics:
                entry_dict["audio_metrics"] = entry.audio_metrics
            
            data.append(entry_dict)
        
        return json.dumps(data, indent=2, ensure_ascii=False)
    
    def save(self):
        """Sauvegarde le journal dans le fichier de stockage"""
        if not self.storage_path:
            return
        
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            f.write(self.export_to_json())
    
    def load(self, file_path: str):
        """
        Charge un journal depuis un fichier JSON.
        
        Args:
            file_path: Chemin du fichier JSON
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        self.entries = []
        for item in data:
            entry = JournalEntry(
                date=item["date"],
                session_id=item["session_id"],
                exercise_type=item["exercise_type"],
                duration_minutes=item["duration_minutes"],
                user_feedback=item.get("user_feedback", ""),
                audio_metrics=item.get("audio_metrics", {}),
                score_before=item.get("score_before", 0),
                score_after=item.get("score_after", 0),
                next_recommendation=item.get("next_recommendation", ""),
                mood=item.get("mood", ""),
                context=item.get("context", "")
            )
            self.entries.append(entry)
    
    def delete_entry(self, session_id: str) -> bool:
        """
        Supprime une entrée du journal.
        
        Args:
            session_id: ID de la session à supprimer
            
        Returns:
            True si supprimé, False si non trouvé
        """
        for i, entry in enumerate(self.entries):
            if entry.session_id == session_id:
                self.entries.pop(i)
                if self.storage_path:
                    self.save()
                return True
        return False
    
    def clear_all(self):
        """Supprime toutes les entrées du journal"""
        self.entries = []
        if self.storage_path:
            self.save()
