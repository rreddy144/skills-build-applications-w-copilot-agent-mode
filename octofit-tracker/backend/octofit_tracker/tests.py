from django.test import TestCase
from .models import User, Team, Activity, Workout, Leaderboard

class ModelTests(TestCase):
    def setUp(self):
        self.team = Team.objects.create(name='Test Team')
        self.user = User.objects.create(email='test@example.com', name='Test User', team=self.team)
        self.activity = Activity.objects.create(user=self.user, type='run', duration=10)
        self.workout = Workout.objects.create(user=self.user, description='Test Workout')
        self.leaderboard = Leaderboard.objects.create(team=self.team, points=50)

    def test_user(self):
        self.assertEqual(self.user.email, 'test@example.com')

    def test_team(self):
        self.assertEqual(self.team.name, 'Test Team')

    def test_activity(self):
        self.assertEqual(self.activity.type, 'run')

    def test_workout(self):
        self.assertEqual(self.workout.description, 'Test Workout')

    def test_leaderboard(self):
        self.assertEqual(self.leaderboard.points, 50)
