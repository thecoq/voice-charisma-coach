"""
Module de coaching vocal - Analyse audio et amélioration de la voix/diction
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
import random


class VoiceAnalysisType(Enum):
    """Types d'analyses vocales disponibles"""
    DICTION = "diction"
    SPEECH_RATE = "speech_rate"
    PAUSES = "pauses"
    INTONATION = "intonation"
    VOLUME = "volume"
    VERBAL_TICS = "tics_verbaux"
    PROJECTION = "projection"


@dataclass
class VoiceMetrics:
    """Métriques d'analyse vocale"""
    speech_rate: float = 0.0  # mots par minute
    pause_count: int = 0
    pause_duration_avg: float = 0.0  # secondes
    volume_avg: float = 0.0  # dB
    volume_stability: float = 0.0  # 0-100
    intonation_variance: float = 0.0  # Hz
    verbal_tics_count: int = 0
    diction_score: float = 0.0  # 0-100
    confidence_score: float = 0.0  # 0-100


@dataclass
class Exercise:
    """Exercice de coaching vocal"""
    name: str
    description: str
    duration_seconds: int
    target_metric: VoiceAnalysisType
    instructions: List[str]
    difficulty: int = 1  # 1-5


@dataclass
class VoiceAnalysisResult:
    """Résultat complet d'une analyse vocale"""
    metrics: VoiceMetrics
    detected_issues: List[str]
    recommended_exercises: List[Exercise]
    overall_score: float  # 0-100
    feedback: str


class VoiceCoach:
    """
    Coach IA pour l'analyse et l'amélioration de la voix.
    
    Fonctionnalités:
    - Analyse de diction
    - Analyse du débit
    - Analyse des pauses
    - Analyse de l'intonation
    - Analyse du volume
    - Détection de tics verbaux
    - Exercices de projection
    """
    
    # Tics verbaux communs en français
    COMMON_VERBAL_TICS = [
        "euh", "hum", "donc", "voilà", "en fait",
        "du coup", "genre", "style", "quoi", "tu vois"
    ]
    
    # Débit de parole cible (mots par minute)
    TARGET_SPEECH_RATE_MIN = 120
    TARGET_SPEECH_RATE_MAX = 160
    
    def __init__(self):
        self.session_history: List[VoiceAnalysisResult] = []
    
    def analyze_audio(self, audio_data: bytes, language: str = "fr") -> VoiceAnalysisResult:
        """
        Analyse un fichier audio et retourne les métriques et recommandations.
        
        Args:
            audio_data: Données audio brutes
            language: Langue de l'audio (défaut: français)
            
        Returns:
            VoiceAnalysisResult avec métriques, problèmes détectés et exercices
        """
        # Simulation d'analyse (dans une implémentation réelle, utiliserait des modèles ML)
        metrics = self._extract_metrics(audio_data)
        issues = self._detect_issues(metrics)
        exercises = self._generate_exercises(issues, metrics)
        overall_score = self._calculate_overall_score(metrics)
        feedback = self._generate_feedback(metrics, issues)
        
        result = VoiceAnalysisResult(
            metrics=metrics,
            detected_issues=issues,
            recommended_exercises=exercises,
            overall_score=overall_score,
            feedback=feedback
        )
        
        self.session_history.append(result)
        return result
    
    def _extract_metrics(self, audio_data: bytes) -> VoiceMetrics:
        """Extrait les métriques vocales depuis les données audio"""
        # Dans une implémentation réelle, utiliserait:
        # - librosa pour l'analyse spectrale
        # - whisper ou autre pour la transcription
        # - modèles personnalisés pour les métriques
        
        # Simulation pour le MVP
        return VoiceMetrics(
            speech_rate=random.uniform(100, 200),
            pause_count=random.randint(5, 30),
            pause_duration_avg=random.uniform(0.3, 2.0),
            volume_avg=random.uniform(-30, -10),
            volume_stability=random.uniform(60, 95),
            intonation_variance=random.uniform(50, 200),
            verbal_tics_count=random.randint(0, 15),
            diction_score=random.uniform(50, 95),
            confidence_score=random.uniform(40, 90)
        )
    
    def _detect_issues(self, metrics: VoiceMetrics) -> List[str]:
        """Détecte les problèmes basés sur les métriques"""
        issues = []
        
        if metrics.speech_rate < self.TARGET_SPEECH_RATE_MIN:
            issues.append("Débit trop lent - risque de perdre l'attention de l'auditoire")
        elif metrics.speech_rate > self.TARGET_SPEECH_RATE_MAX:
            issues.append("Débit trop rapide - peut nuire à la clarté et à la compréhension")
        
        if metrics.pause_count < 3:
            issues.append("Pas assez de pauses - le discours manque de respiration")
        elif metrics.pause_duration_avg > 1.5:
            issues.append("Pauses trop longues - peuvent créer des silences gênants")
        
        if metrics.volume_stability < 70:
            issues.append("Volume instable - manque de contrôle de la projection")
        
        if metrics.verbal_tics_count > 10:
            issues.append(f"Trop de tics verbaux ({metrics.verbal_tics_count}) - distraient l'auditoire")
        
        if metrics.diction_score < 70:
            issues.append("Diction imprécise - certains mots ne sont pas clairement articulés")
        
        if metrics.confidence_score < 60:
            issues.append("Manque de confiance audible dans la voix")
        
        return issues
    
    def _generate_exercises(self, issues: List[str], metrics: VoiceMetrics) -> List[Exercise]:
        """Génère 3 exercices ciblés basés sur les problèmes détectés"""
        exercises = []
        
        # Exercice pour le débit
        if any("débit" in issue.lower() for issue in issues):
            if metrics.speech_rate > self.TARGET_SPEECH_RATE_MAX:
                exercises.append(Exercise(
                    name="Ralentissement conscient",
                    description="Parler plus lentement en marquant chaque syllabe",
                    duration_seconds=180,
                    target_metric=VoiceAnalysisType.SPEECH_RATE,
                    instructions=[
                        "Lisez le texte suivant en comptant mentalement '1-2' entre chaque mot",
                        "Marquez une micro-pause aux virgules et points",
                        "Respirez profondément avant de commencer"
                    ],
                    difficulty=2
                ))
            else:
                exercises.append(Exercise(
                    name="Accélération progressive",
                    description="Augmenter graduellement le débit tout en restant clair",
                    duration_seconds=180,
                    target_metric=VoiceAnalysisType.SPEECH_RATE,
                    instructions=[
                        "Commencez à parler normalement",
                        "Accélérez progressivement sur 30 secondes",
                        "Maintenez le rythme accéléré 60 secondes",
                        "Revenez au rythme normal en gardant la clarté"
                    ],
                    difficulty=2
                ))
        
        # Exercice pour les pauses
        if any("pause" in issue.lower() for issue in issues):
            exercises.append(Exercise(
                name="Maîtrise des pauses",
                description="Apprendre à utiliser les pauses stratégiquement",
                duration_seconds=120,
                target_metric=VoiceAnalysisType.PAUSES,
                instructions=[
                    "Lisez une phrase",
                    "Faites une pause de 2 secondes avant le point important",
                    "Reprenez avec plus d'énergie",
                    "Répétez 5 fois"
                ],
                difficulty=1
            ))
        
        # Exercice pour les tics verbaux
        if any("tics" in issue.lower() for issue in issues):
            exercises.append(Exercise(
                name="Élimination des tics",
                description="Remplacer les tics verbaux par des silences",
                duration_seconds=240,
                target_metric=VoiceAnalysisType.VERBAL_TICS,
                instructions=[
                    "Enregistrez-vous parlant pendant 2 minutes",
                    "À chaque envie de dire 'euh', faites un silence",
                    "Respirez calmement pendant ce silence",
                    "Reprenez votre phrase"
                ],
                difficulty=3
            ))
        
        # Exercice pour la diction
        if any("diction" in issue.lower() for issue in issues):
            exercises.append(Exercise(
                name="Articulation exagérée",
                description="Sur-articuler pour améliorer la clarté",
                duration_seconds=180,
                target_metric=VoiceAnalysisType.DICTION,
                instructions=[
                    "Lisez des virelangues en exagérant chaque consonne",
                    "Ouvrez bien la bouche",
                    "Projetez votre voix vers l'avant",
                    "Répétez chaque phrase 3 fois"
                ],
                difficulty=2
            ))
        
        # Exercice pour la projection
        if any("volume" in issue.lower() for issue in issues) or any("confiance" in issue.lower() for issue in issues):
            exercises.append(Exercise(
                name="Projection vocale",
                description="Améliorer la puissance et la stabilité de la voix",
                duration_seconds=150,
                target_metric=VoiceAnalysisType.PROJECTION,
                instructions=[
                    "Tenez-vous droit, pieds écartés de la largeur des épaules",
                    "Respirez profondément par le diaphragme",
                    "Projetez votre voix comme si vous parliez à quelqu'un au fond de la salle",
                    "Maintenez un volume constant pendant 30 secondes"
                ],
                difficulty=2
            ))
        
        # Si aucun problème spécifique, exercice de respiration de base
        if len(exercises) == 0:
            exercises.append(Exercise(
                name="Respiration diaphragmatique",
                description="Renforcer le soutien respiratoire",
                duration_seconds=180,
                target_metric=VoiceAnalysisType.VOLUME,
                instructions=[
                    "Allongez-vous ou asseyez-vous confortablement",
                    "Placez une main sur votre ventre",
                    "Inspirez par le nez en gonflant le ventre (4 secondes)",
                    "Retenez l'air (4 secondes)",
                    "Expirez lentement par la bouche (6 secondes)"
                ],
                difficulty=1
            ))
        
        # Compléter jusqu'à 3 exercices
        while len(exercises) < 3:
            exercises.append(Exercise(
                name="Lecture expressive",
                description="Lire un texte avec variation d'intonation",
                duration_seconds=180,
                target_metric=VoiceAnalysisType.INTONATION,
                instructions=[
                    "Choisissez un paragraphe de texte",
                    "Lisez-le en variant l'intonation",
                    "Soulignez les mots importants avec votre voix",
                    "Enregistrez-vous et écoutez"
                ],
                difficulty=2
            ))
        
        return exercises[:3]
    
    def _calculate_overall_score(self, metrics: VoiceMetrics) -> float:
        """Calcule un score global de 0-100"""
        weights = {
            'diction': 0.20,
            'speech_rate': 0.15,
            'pauses': 0.15,
            'volume_stability': 0.15,
            'intonation': 0.10,
            'verbal_tics': 0.15,
            'confidence': 0.10
        }
        
        # Score de débit (optimal entre 120-160 mpm)
        if self.TARGET_SPEECH_RATE_MIN <= metrics.speech_rate <= self.TARGET_SPEECH_RATE_MAX:
            rate_score = 100
        else:
            deviation = min(
                abs(metrics.speech_rate - self.TARGET_SPEECH_RATE_MIN),
                abs(metrics.speech_rate - self.TARGET_SPEECH_RATE_MAX)
            )
            rate_score = max(0, 100 - deviation)
        
        # Score de pauses (idéal: 5-15 pauses, durée moyenne 0.5-1.2s)
        pause_score = 100
        if metrics.pause_count < 3 or metrics.pause_count > 25:
            pause_score -= 30
        if metrics.pause_duration_avg > 1.5:
            pause_score -= 20
        
        # Score de tics verbaux
        tics_score = max(0, 100 - (metrics.verbal_tics_count * 5))
        
        overall = (
            metrics.diction_score * weights['diction'] +
            rate_score * weights['speech_rate'] +
            pause_score * weights['pauses'] +
            metrics.volume_stability * weights['volume_stability'] +
            metrics.intonation_variance / 2 * weights['intonation'] +  # Normalisation
            tics_score * weights['verbal_tics'] +
            metrics.confidence_score * weights['confidence']
        )
        
        return min(100, max(0, overall))
    
    def _generate_feedback(self, metrics: VoiceMetrics, issues: List[str]) -> str:
        """Génère un feedback constructif et motivant"""
        if len(issues) == 0:
            return "Excellent travail ! Votre voix est claire, bien rythmée et engageante. Continuez ainsi !"
        
        positive_aspects = []
        if metrics.diction_score >= 80:
            positive_aspects.append("votre diction est claire")
        if metrics.volume_stability >= 80:
            positive_aspects.append("votre projection est stable")
        if self.TARGET_SPEECH_RATE_MIN <= metrics.speech_rate <= self.TARGET_SPEECH_RATE_MAX:
            positive_aspects.append("votre débit est optimal")
        if metrics.confidence_score >= 70:
            positive_aspects.append("votre confiance est audible")
        
        feedback_parts = []
        
        if positive_aspects:
            feedback_parts.append(f"Bonne nouvelle : {' et '.join(positive_aspects)}.")
        
        if len(issues) <= 2:
            feedback_parts.append(f"Pour progresser, concentrez-vous sur : {issues[0]}.")
            if len(issues) > 1:
                feedback_parts.append(f"En second lieu : {issues[1]}.")
        else:
            feedback_parts.append("Plusieurs axes d'amélioration ont été identifiés.")
            feedback_parts.append("Les exercices proposés vous aideront à progresser étape par étape.")
        
        feedback_parts.append("La régularité est la clé du succès - pratiquez quelques minutes chaque jour !")
        
        return " ".join(feedback_parts)
    
    def get_progress_summary(self) -> Dict[str, Any]:
        """Résumé de la progression sur toutes les sessions"""
        if not self.session_history:
            return {"message": "Aucune session enregistrée"}
        
        scores = [r.overall_score for r in self.session_history]
        return {
            "total_sessions": len(self.session_history),
            "average_score": sum(scores) / len(scores),
            "best_score": max(scores),
            "trend": "improving" if len(scores) > 1 and scores[-1] > scores[0] else "stable",
            "recent_scores": scores[-5:]  # 5 dernières sessions
        }
