import pandas as pd
import numpy as np
from typing import List, Dict, Tuple
from ..models.schemas import TeamStats
from .predictor import predictor

class SeasonSimulator:
    def __init__(self, teams: List[str]):
        self.teams = sorted(teams)
        self.fixtures = self._generate_fixtures()
    
    def _generate_fixtures(self) -> List[Tuple[str, str]]:
        """Generate all fixtures (home and away)"""
        fixtures = []
        for home in self.teams:
            for away in self.teams:
                if home != away:
                    fixtures.append((home, away))
        return fixtures
    
    def simulate(self, team_stats_df: pd.DataFrame) -> List[TeamStats]:
        """Simulate the entire season"""
        # Initialize table
        table = {
            team: TeamStats(
                team=team,
                played=0,
                wins=0,
                draws=0,
                losses=0,
                goals_for=0,
                goals_against=0,
                goal_diff=0,
                points=0
            ) for team in self.teams
        }
        
        # Simulate each fixture
        for home, away in self.fixtures:
            home_stats = team_stats_df[team_stats_df["Team"] == home].iloc[0]
            away_stats = team_stats_df[team_stats_df["Team"] == away].iloc[0]
            
            # Create feature array
            features = np.array([[
                home_stats["avg_goals_scored"],
                home_stats["avg_goals_conceded"],
                home_stats["avg_points"],
                away_stats["avg_goals_scored"],
                away_stats["avg_goals_conceded"],
                away_stats["avg_points"]
            ]])
            
            # Predict result
            result, home_points, away_points, _ = predictor.predict(features)
            
            # Simulate goals (using Poisson distribution)
            home_goals = np.random.poisson(home_stats["avg_goals_scored"])
            away_goals = np.random.poisson(away_stats["avg_goals_scored"])
            
            # Update stats
            self._update_team_stats(table[home], home_goals, away_goals, home_points, result == 'H')
            self._update_team_stats(table[away], away_goals, home_goals, away_points, result == 'A')
        
        # Calculate goal differences and sort
        for team in table.values():
            team.goal_diff = team.goals_for - team.goals_against
        
        sorted_table = sorted(
            table.values(),
            key=lambda x: (x.points, x.goal_diff, x.goals_for),
            reverse=True
        )
        
        return sorted_table
    
    def _update_team_stats(self, team: TeamStats, goals_for: int, 
                          goals_against: int, points: int, is_win: bool):
        """Update team statistics after a match"""
        team.played += 1
        team.goals_for += goals_for
        team.goals_against += goals_against
        team.points += points
        
        if is_win:
            team.wins += 1
        elif points == 1:
            team.draws += 1
        else:
            team.losses += 1