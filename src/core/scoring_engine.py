"""
Moteur de scoring - Attribution de scores explicables et suivables
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from datetime import datetime
from enum import Enum


class ScoreDimension(Enum):
    """Dimensions de scoring"""
    DICTION = "diction"
    VOICE_STABILITY = "voice_stability"
    SPEECH_RATE = "speech_rate"
    PAUSE_CONTROL = "pause_control"
    CONFIDENCE = "confidence"
    HABIT_ADHERENCE = "habit_adherence"


@dataclass
class ScoreBreakdown:
    """Détail d'un score avec explications"""
    dimension: ScoreDimension
    score: float  # 0-100
    explanation: str
    observed_signals: List[str]
    recommended_action: str
    trend: str = "stable"  # improving, declining, stable


@dataclass
class OverallScore:
    """Score global avec breakdown"""
    total: float  # 0-100
    breakdown: List[ScoreBreakdown]
    date: datetime
    session_id: str
    summary: str


class ScoringEngine:
    """
    Moteur de scoring pour attribuer des scores explicables.
    
    Dimensions:
    - Diction
    - Voice Stability
    - Speech Rate
    - Pause Control
    - Confidence
    - Habit Adherence
    
    Échelle: 0-100
    Explicabilité requise: Oui
    """
    
    def __init__(self):
        self.score_history: List[OverallScore] = []
        
        # Poids par dimension (peut être personnalisé)
        self.dimension_weights = {
            ScoreDimension.DICTION: 0.20,
            ScoreDimension.VOICE_STABILITY: 0.15,
            ScoreDimension.SPEECH_RATE: 0.15,
            ScoreDimension.PAUSE_CONTROL: 0.15,
            ScoreDimension.CONFIDENCE: 0.15,
            ScoreDimension.HABIT_ADHERENCE: 0.20
        }
    
    def calculate_score(
        self,
        session_id: str,
        metrics: Dict[str, Any],
        habit_data: Optional[Dict[str, Any]] = None
    ) -> OverallScore:
        """
        Calcule un score complet avec breakdown explicable.
        
        Args:
            session_id: ID unique de la session
            metrics: Métriques vocales depuis VoiceCoach
            habit_data: Données d'habitudes depuis HabitCoach
            
        Returns:
            OverallScore avec breakdown détaillé
        """
        breakdown = []
        
        # Score de diction
        diction_breakdown = self._score_diction(metrics)
        breakdown.append(diction_breakdown)
        
        # Score de stabilité vocale
        stability_breakdown = self._score_voice_stability(metrics)
        breakdown.append(stability_breakdown)
        
        # Score de débit
        rate_breakdown = self._score_speech_rate(metrics)
        breakdown.append(rate_breakdown)
        
        # Score de contrôle des pauses
        pause_breakdown = self._score_pause_control(metrics)
        breakdown.append(pause_breakdown)
        
        # Score de confiance
        confidence_breakdown = self._score_confidence(metrics)
        breakdown.append(confidence_breakdown)
        
        # Score d'adhérence aux habitudes
        habit_breakdown = self._score_habit_adherence(habit_data or {})
        breakdown.append(habit_breakdown)
        
        # Calcul du score total pondéré
        total = sum(
            b.score * self.dimension_weights[b.dimension]
            for b in breakdown
        )
        
        # Générer un résumé
        summary = self._generate_summary(breakdown, total)
        
        overall_score = OverallScore(
            total=round(total, 1),
            breakdown=breakdown,
            date=datetime.now(),
            session_id=session_id,
            summary=summary
        )
        
        self.score_history.append(overall_score)
        return overall_score
    
    def _score_diction(self, metrics: Dict[str, Any]) -> ScoreBreakdown:
        """Score de diction basé sur la clarté articulatoire"""
        diction_score = metrics.get("diction_score", 70)
        
        signals = []
        if diction_score >= 85:
            explanation = "Excellente articulation, tous les sons sont clairement distinguables."
            signals.append("Consonnes bien marquées")
            signals.append("Voyelles pleinement réalisées")
            action = "Maintenez cette qualité d'articulation."
            trend = "improving" if diction_score > 80 else "stable"
        elif diction_score >= 70:
            explanation = "Bonne diction globale avec quelques imprécisions mineures."
            signals.append("La plupart des mots sont clairs")
            signals.append("Quelques finales de mots peu marquées")
            action = "Concentrez-vous sur la fin des mots lors de vos exercices."
            trend = "stable"
        else:
            explanation = "Diction à améliorer, certains mots manquent de clarté."
            signals.append("Consonnes finales souvent omises")
            signals.append("Articulation parfois paresseuse")
            action = "Pratiquez les exercices d'articulation exagérée 5 minutes par jour."
            trend = "declining" if diction_score < 60 else "stable"
        
        return ScoreBreakdown(
            dimension=ScoreDimension.DICTION,
            score=diction_score,
            explanation=explanation,
            observed_signals=signals,
            recommended_action=action,
            trend=trend
        )
    
    def _score_voice_stability(self, metrics: Dict[str, Any]) -> ScoreBreakdown:
        """Score de stabilité vocale"""
        stability = metrics.get("volume_stability", 70)
        
        signals = []
        if stability >= 85:
            explanation = "Voix très stable avec un excellent contrôle du volume."
            signals.append("Volume constant tout au long du discours")
            signals.append("Pas de variations brusques")
            action = "Continuez à utiliser votre respiration diaphragmatique."
            trend = "improving"
        elif stability >= 70:
            explanation = "Stabilité correcte avec quelques fluctuations."
            signals.append("Volume globalement maîtrisé")
            signals.append("Quelques baisses en fin de phrase")
            action = "Travaillez le soutien respiratoire sur les phrases longues."
            trend = "stable"
        else:
            explanation = "Volume instable, manque de contrôle respiratoire."
            signals.append("Variations importantes de volume")
            signals.append("Voix qui faiblit en fin de phrase")
            action = "Exercice quotidien : maintenir un 'sss' pendant 20 secondes."
            trend = "declining" if stability < 60 else "stable"
        
        return ScoreBreakdown(
            dimension=ScoreDimension.VOICE_STABILITY,
            score=stability,
            explanation=explanation,
            observed_signals=signals,
            recommended_action=action,
            trend=trend
        )
    
    def _score_speech_rate(self, metrics: Dict[str, Any]) -> ScoreBreakdown:
        """Score de débit de parole"""
        speech_rate = metrics.get("speech_rate", 140)  # mots par minute
        
        signals = []
        
        # Optimal entre 120-160 mpm
        if 120 <= speech_rate <= 160:
            rate_score = 90 + (10 * (1 - abs(speech_rate - 140) / 20))
            explanation = "Débit optimal, facile à suivre et engageant."
            signals.append(f"{int(speech_rate)} mots/minute - dans la zone cible")
            action = "Parfait ! Maintenez ce rythme naturel."
            trend = "stable"
        elif speech_rate < 120:
            rate_score = max(0, 100 - (120 - speech_rate) * 1.5)
            explanation = "Débit trop lent, risque de perdre l'attention."
            signals.append(f"{int(speech_rate)} mots/minute - en dessous de la cible")
            signals.append("Pauses potentiellement trop longues")
            action = "Essayez de lire légèrement plus vite que votre confort."
            trend = "declining" if speech_rate < 100 else "stable"
        else:
            rate_score = max(0, 100 - (speech_rate - 160) * 1.5)
            explanation = "Débit trop rapide, peut nuire à la compréhension."
            signals.append(f"{int(speech_rate)} mots/minute - au-dessus de la cible")
            signals.append("Risque de manger des syllabes")
            action = "Marquez des micro-pauses entre chaque groupe de sens."
            trend = "declining" if speech_rate > 180 else "stable"
        
        return ScoreBreakdown(
            dimension=ScoreDimension.SPEECH_RATE,
            score=rate_score,
            explanation=explanation,
            observed_signals=signals,
            recommended_action=action,
            trend=trend
        )
    
    def _score_pause_control(self, metrics: Dict[str, Any]) -> ScoreBreakdown:
        """Score de contrôle des pauses"""
        pause_count = metrics.get("pause_count", 10)
        pause_duration_avg = metrics.get("pause_duration_avg", 0.8)
        
        # Score basé sur la fréquence et la durée des pauses
        pause_score = 100
        
        signals = []
        
        if pause_count < 3:
            pause_score -= 30
            signals.append("Pas assez de pauses (< 3)")
            explanation_partielle = "Discours trop continu, manque de respiration."
        elif pause_count > 25:
            pause_score -= 20
            signals.append("Trop de pauses (> 25)")
            explanation_partielle = "Discours haché, fluidité affectée."
        else:
            signals.append(f"{pause_count} pauses bien réparties")
            explanation_partielle = ""
        
        if pause_duration_avg > 1.5:
            pause_score -= 25
            signals.append(f"Pauses trop longues ({pause_duration_avg:.1f}s en moyenne)")
            if explanation_partielle:
                explanation = explanation_partielle + " Pauses trop longues."
            else:
                explanation = "Pauses trop longues, créent des silences gênants."
        elif pause_duration_avg < 0.3:
            pause_score -= 15
            signals.append("Pauses trop courtes, pas assez respiratoires")
            if explanation_partielle:
                explanation = explanation_partielle + " Pauses insuffisantes."
            else:
                explanation = "Pauses trop courtes pour être efficaces."
        else:
            signals.append(f"Durée moyenne idéale ({pause_duration_avg:.1f}s)")
            if not explanation_partielle:
                explanation = "Excellent contrôle des pauses."
            else:
                explanation = explanation_partielle
        
        if pause_score >= 80:
            action = "Votre utilisation des pauses est naturelle et efficace."
            trend = "improving"
        elif pause_score >= 60:
            action = "Travaillez la régularité de vos pauses."
            trend = "stable"
        else:
            action = "Exercice : lisez en marquant une pause à chaque virgule."
            trend = "declining" if pause_score < 50 else "stable"
        
        return ScoreBreakdown(
            dimension=ScoreDimension.PAUSE_CONTROL,
            score=max(0, pause_score),
            explanation=explanation,
            observed_signals=signals,
            recommended_action=action,
            trend=trend
        )
    
    def _score_confidence(self, metrics: Dict[str, Any]) -> ScoreBreakdown:
        """Score de confiance audible"""
        confidence = metrics.get("confidence_score", 65)
        
        signals = []
        if confidence >= 80:
            explanation = "Confiance clairement audible dans votre voix."
            signals.append("Voix assurée et projetée")
            signals.append("Ton convaincant")
            action = "Vous êtes prêt(e) pour des situations plus challengantes !"
            trend = "improving"
        elif confidence >= 60:
            explanation = "Confiance correcte avec quelques hésitations."
            signals.append("Voix globalement assurée")
            signals.append("Quelques moments d'hésitation")
            action = "Pratiquez devant un miroir pour renforcer la confiance."
            trend = "stable"
        else:
            explanation = "Manque de confiance audible, voix timide."
            signals.append("Volume faible")
            signals.append("Hésitations fréquentes")
            action = "Commencez par des exercices courts et valorisants."
            trend = "declining" if confidence < 50 else "stable"
        
        return ScoreBreakdown(
            dimension=ScoreDimension.CONFIDENCE,
            score=confidence,
            explanation=explanation,
            observed_signals=signals,
            recommended_action=action,
            trend=trend
        )
    
    def _score_habit_adherence(self, habit_data: Dict[str, Any]) -> ScoreBreakdown:
        """Score d'adhérence aux habitudes"""
        completion_rate = habit_data.get("completion_rate", 50)
        current_streak = habit_data.get("current_streak", 0)
        
        # Combiner completion rate et streak
        habit_score = (completion_rate * 0.7) + (min(current_streak * 5, 30) * 0.3)
        habit_score = min(100, habit_score)
        
        signals = []
        if completion_rate >= 80:
            signals.append(f"Taux de completion excellent ({completion_rate:.0f}%)")
        elif completion_rate >= 50:
            signals.append(f"Taux de completion correct ({completion_rate:.0f}%)")
        else:
            signals.append(f"Taux de completion à améliorer ({completion_rate:.0f}%)")
        
        if current_streak >= 7:
            signals.append(f"Belle série de {current_streak} jours !")
        elif current_streak >= 3:
            signals.append(f"Série en cours : {current_streak} jours")
        else:
            signals.append("Commencez une série !")
        
        if habit_score >= 80:
            explanation = "Excellente régularité dans la pratique."
            action = "Votre discipline paie ! Continuez sur cette lancée."
            trend = "improving"
        elif habit_score >= 60:
            explanation = "Bonne adhérence avec place pour l'amélioration."
            action = "Essayez de pratiquer à la même heure chaque jour."
            trend = "stable"
        else:
            explanation = "Pratique irrégulière, difficult à maintenir l'habitude."
            action = "Réduisez la durée à 3 minutes mais faites-le tous les jours."
            trend = "declining" if completion_rate < 40 else "stable"
        
        return ScoreBreakdown(
            dimension=ScoreDimension.HABIT_ADHERENCE,
            score=habit_score,
            explanation=explanation,
            observed_signals=signals,
            recommended_action=action,
            trend=trend
        )
    
    def _generate_summary(self, breakdown: List[ScoreBreakdown], total: float) -> str:
        """Génère un résumé synthétique du score"""
        strengths = [b for b in breakdown if b.score >= 80]
        weaknesses = [b for b in breakdown if b.score < 60]
        
        summary_parts = []
        
        if total >= 80:
            summary_parts.append(f"Excellent score global ({total:.0f}/100) !")
        elif total >= 60:
            summary_parts.append(f"Bon score global ({total:.0f}/100).")
        else:
            summary_parts.append(f"Score global ({total:.0f}/100) - des progrès sont possibles.")
        
        if strengths:
            strength_names = [s.dimension.value.replace("_", " ") for s in strengths]
            summary_parts.append(f"Points forts : {', '.join(strength_names)}.")
        
        if weaknesses:
            weak_names = [w.dimension.value.replace("_", " ") for w in weaknesses]
            summary_parts.append(f"À travailler : {', '.join(weak_names)}.")
        
        # Action prioritaire
        if weaknesses:
            priority_action = weaknesses[0].recommended_action
            summary_parts.append(f"Action prioritaire : {priority_action}")
        
        return " ".join(summary_parts)
    
    def get_progress_trend(self, sessions: int = 5) -> Dict[str, Any]:
        """
        Analyse la tendance de progression sur les dernières sessions.
        
        Args:
            sessions: Nombre de sessions à analyser
            
        Returns:
            Tendances par dimension
        """
        if len(self.score_history) < 2:
            return {"message": "Pas assez de données pour analyser la tendance"}
        
        recent = self.score_history[-sessions:]
        
        trends = {}
        for dimension in ScoreDimension:
            scores = [
                b.score for score in recent
                for b in score.breakdown if b.dimension == dimension
            ]
            
            if len(scores) >= 2:
                if scores[-1] > scores[0] + 5:
                    trend = "improving"
                elif scores[-1] < scores[0] - 5:
                    trend = "declining"
                else:
                    trend = "stable"
                
                trends[dimension.value] = {
                    "trend": trend,
                    "first_score": scores[0],
                    "last_score": scores[-1],
                    "change": scores[-1] - scores[0]
                }
        
        # Tendance globale
        total_scores = [s.total for s in recent]
        overall_trend = "improving" if total_scores[-1] > total_scores[0] else "stable"
        
        return {
            "overall_trend": overall_trend,
            "by_dimension": trends,
            "sessions_analyzed": len(recent)
        }
