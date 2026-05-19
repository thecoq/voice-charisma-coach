"""
Tests unitaires pour VoiceCharisma Coach
"""

import unittest
from datetime import datetime, timedelta

from src.modules.voice_coach import VoiceCoach, VoiceMetrics, Exercise
from src.modules.habit_coach import HabitCoach, HabitStatus
from src.core.scoring_engine import ScoringEngine, ScoreDimension
from src.core.journal_engine import JournalEngine


class TestVoiceCoach(unittest.TestCase):
    """Tests pour le module VoiceCoach"""
    
    def setUp(self):
        self.coach = VoiceCoach()
    
    def test_analyze_audio_returns_result(self):
        """L'analyse audio retourne un résultat valide"""
        result = self.coach.analyze_audio(b"fake_audio")
        
        self.assertIsNotNone(result)
        self.assertIsInstance(result.overall_score, float)
        self.assertEqual(len(result.recommended_exercises), 3)
    
    def test_metrics_extraction(self):
        """Les métriques sont correctement extraites"""
        result = self.coach.analyze_audio(b"fake_audio")
        
        self.assertIsInstance(result.metrics.speech_rate, float)
        self.assertIsInstance(result.metrics.pause_count, int)
        self.assertIsInstance(result.metrics.diction_score, float)
    
    def test_feedback_generation(self):
        """Le feedback est généré correctement"""
        result = self.coach.analyze_audio(b"fake_audio")
        
        self.assertIsInstance(result.feedback, str)
        self.assertGreater(len(result.feedback), 10)
    
    def test_progress_summary(self):
        """Le résumé de progression fonctionne"""
        # Simuler plusieurs sessions
        for _ in range(3):
            self.coach.analyze_audio(b"fake_audio")
        
        summary = self.coach.get_progress_summary()
        
        self.assertEqual(summary["total_sessions"], 3)
        self.assertIn("average_score", summary)
        self.assertIn("trend", summary)


class TestHabitCoach(unittest.TestCase):
    """Tests pour le module HabitCoach"""
    
    def setUp(self):
        self.coach = HabitCoach()
    
    def test_create_daily_routine(self):
        """Création d'une routine quotidienne"""
        routine = self.coach.create_daily_routine(
            available_minutes=10,
            focus_areas=["diction", "respiration"]
        )
        
        self.assertIsNotNone(routine)
        self.assertGreater(len(routine.goals), 0)
        self.assertLessEqual(routine.total_duration_minutes, 15)
    
    def test_complete_goal(self):
        """Complétion d'un objectif"""
        routine = self.coach.create_daily_routine(
            available_minutes=10,
            focus_areas=["diction"]
        )
        
        if routine.goals:
            goal_id = routine.goals[0].id
            success = self.coach.complete_goal(goal_id)
            
            self.assertTrue(success)
            self.assertTrue(routine.goals[0].completed)
    
    def test_streak_tracking(self):
        """Suivi du streak"""
        info = self.coach.get_streak_info()
        
        self.assertIn("current_streak", info)
        self.assertIn("longest_streak", info)
        self.assertIn("completion_rate", info)
    
    def test_motivational_message(self):
        """Message motivant généré"""
        message = self.coach.get_motivational_message("low_confidence")
        
        self.assertIsInstance(message, str)
        self.assertGreater(len(message), 20)


class TestScoringEngine(unittest.TestCase):
    """Tests pour le moteur de scoring"""
    
    def setUp(self):
        self.scorer = ScoringEngine()
    
    def test_calculate_score(self):
        """Calcul du score global"""
        score = self.scorer.calculate_score(
            session_id="test_1",
            metrics={
                "diction_score": 80,
                "volume_stability": 75,
                "speech_rate": 140,
                "pause_count": 8,
                "pause_duration_avg": 0.8,
                "confidence_score": 70
            },
            habit_data={"completion_rate": 80, "current_streak": 5}
        )
        
        self.assertIsInstance(score.total, float)
        self.assertGreaterEqual(score.total, 0)
        self.assertLessEqual(score.total, 100)
        self.assertEqual(len(score.breakdown), 6)  # 6 dimensions
    
    def test_score_breakdown_explainable(self):
        """Chaque dimension a une explication"""
        score = self.scorer.calculate_score(
            session_id="test_2",
            metrics={
                "diction_score": 70,
                "volume_stability": 65,
                "speech_rate": 130,
                "pause_count": 10,
                "pause_duration_avg": 1.0,
                "confidence_score": 60
            }
        )
        
        for breakdown in score.breakdown:
            self.assertIsInstance(breakdown.explanation, str)
            self.assertGreater(len(breakdown.explanation), 10)
            self.assertIsInstance(breakdown.recommended_action, str)
    
    def test_progress_trend(self):
        """Analyse de tendance"""
        # Créer plusieurs scores
        for i in range(5):
            self.scorer.calculate_score(
                session_id=f"test_{i}",
                metrics={
                    "diction_score": 70 + i * 2,
                    "volume_stability": 70,
                    "speech_rate": 140,
                    "pause_count": 8,
                    "pause_duration_avg": 0.8,
                    "confidence_score": 70
                }
            )
        
        trend = self.scorer.get_progress_trend(sessions=5)
        
        self.assertIn("overall_trend", trend)
        self.assertIn("by_dimension", trend)


class TestJournalEngine(unittest.TestCase):
    """Tests pour le moteur de journal"""
    
    def setUp(self):
        self.journal = JournalEngine()
    
    def test_log_session(self):
        """Enregistrement d'une session"""
        entry = self.journal.log_session(
            session_id="session_1",
            exercise_type="diction",
            duration_minutes=10,
            audio_metrics={"speech_rate": 140},
            score_before=60,
            score_after=65
        )
        
        self.assertEqual(entry.session_id, "session_1")
        self.assertEqual(entry.exercise_type, "diction")
        self.assertEqual(len(self.journal.entries), 1)
    
    def test_progress_summary(self):
        """Résumé de progression"""
        # Ajouter plusieurs sessions
        for i in range(5):
            self.journal.log_session(
                session_id=f"session_{i}",
                exercise_type="diction",
                duration_minutes=8 + i,
                audio_metrics={},
                score_before=60,
                score_after=65 + i
            )
        
        summary = self.journal.get_progress_summary(days=7)
        
        self.assertEqual(summary["total_sessions"], 5)
        self.assertIn("average_improvement", summary)
    
    def test_export_json(self):
        """Export JSON"""
        self.journal.log_session(
            session_id="session_1",
            exercise_type="projection",
            duration_minutes=5,
            audio_metrics={},
            score_before=50,
            score_after=55
        )
        
        json_str = self.journal.export_to_json()
        
        self.assertIsInstance(json_str, str)
        self.assertIn("session_1", json_str)


if __name__ == "__main__":
    unittest.main()
