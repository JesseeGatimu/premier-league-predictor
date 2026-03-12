import React, { useState, useEffect } from 'react';
import { getTeams, predictMatchByTeams } from '../services/api';
import styled from 'styled-components';

const Container = styled.div`
  max-width: 600px;
  margin: 0 auto;
  padding: 30px;
  background: white;
  border-radius: 16px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
`;

const Title = styled.h2`
  color: #1a1a2e;
  margin-bottom: 24px;
  font-size: 28px;
  font-weight: 700;
  text-align: center;
`;

const Form = styled.div`
  display: flex;
  flex-direction: column;
  gap: 20px;
`;

const SelectGroup = styled.div`
  display: flex;
  flex-direction: column;
  gap: 8px;
`;

const Label = styled.label`
  font-weight: 600;
  color: #0f3460;
  font-size: 16px;
`;

const Select = styled.select`
  padding: 12px 16px;
  border: 2px solid #e0e0e0;
  border-radius: 12px;
  font-size: 16px;
  background: white;
  cursor: pointer;
  transition: border-color 0.2s;

  &:focus {
    outline: none;
    border-color: #0f3460;
  }

  &:hover {
    border-color: #16213e;
  }
`;

const Button = styled.button`
  padding: 14px 24px;
  background: linear-gradient(135deg, #0f3460 0%, #1a1a2e 100%);
  color: white;
  border: none;
  border-radius: 12px;
  font-size: 18px;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 20px rgba(0,0,0,0.2);
  }

  &:disabled {
    background: #ccc;
    cursor: not-allowed;
    transform: none;
    box-shadow: none;
  }
`;

const ResultCard = styled.div`
  margin-top: 30px;
  padding: 20px;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  border-radius: 16px;
  border-left: 8px solid #0f3460;
`;

const ResultTitle = styled.h3`
  margin: 0 0 15px 0;
  color: #0f3460;
  font-size: 22px;
`;

const ResultText = styled.p`
  font-size: 28px;
  font-weight: bold;
  color: #16213e;
  margin: 10px 0;
`;

const PointsText = styled.p`
  color: #1a1a2e;
  margin: 5px 0;
  font-size: 16px;
`;

const Probabilities = styled.div`
  margin-top: 15px;
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
`;

const ProbItem = styled.div`
  background: white;
  padding: 10px 15px;
  border-radius: 20px;
  box-shadow: 0 2px 5px rgba(0,0,0,0.1);
  font-weight: 500;
`;

const MatchPredictor = () => {
  const [teams, setTeams] = useState([]);
  const [homeTeam, setHomeTeam] = useState('');
  const [awayTeam, setAwayTeam] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    // Fetch teams on mount
    const fetchTeams = async () => {
      try {
        const teamsList = await getTeams();
        setTeams(teamsList);
      } catch (err) {
        setError('Failed to load teams. Please refresh.');
      }
    };
    fetchTeams();
  }, []);

  const handlePredict = async () => {
    if (!homeTeam || !awayTeam) {
      setError('Please select both teams.');
      return;
    }
    if (homeTeam === awayTeam) {
      setError('Home and away teams must be different.');
      return;
    }
    setLoading(true);
    setError('');
    try {
      const prediction = await predictMatchByTeams({ home_team: homeTeam, away_team: awayTeam });
      setResult(prediction);
    } catch (err) {
      setError('Prediction failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container>
      <Title>⚽ Predict a Match</Title>
      <Form>
        <SelectGroup>
          <Label>Home Team</Label>
          <Select value={homeTeam} onChange={(e) => setHomeTeam(e.target.value)}>
            <option value="">Select home team</option>
            {teams.map(team => (
              <option key={team} value={team}>{team}</option>
            ))}
          </Select>
        </SelectGroup>

        <SelectGroup>
          <Label>Away Team</Label>
          <Select value={awayTeam} onChange={(e) => setAwayTeam(e.target.value)}>
            <option value="">Select away team</option>
            {teams.map(team => (
              <option key={team} value={team}>{team}</option>
            ))}
          </Select>
        </SelectGroup>

        {error && <div style={{ color: 'red', textAlign: 'center' }}>{error}</div>}

        <Button onClick={handlePredict} disabled={loading}>
          {loading ? 'Predicting...' : 'Predict Outcome'}
        </Button>
      </Form>

      {result && (
        <ResultCard>
          <ResultTitle>Prediction Result</ResultTitle>
          <ResultText>{result.result_full}</ResultText>
          <PointsText>🏠 Home: {result.home_points} pts</PointsText>
          <PointsText>✈️ Away: {result.away_points} pts</PointsText>
          {result.probability && (
            <Probabilities>
              <ProbItem>🏠 Home Win: {(result.probability.H * 100).toFixed(1)}%</ProbItem>
              <ProbItem>🤝 Draw: {(result.probability.D * 100).toFixed(1)}%</ProbItem>
              <ProbItem>✈️ Away Win: {(result.probability.A * 100).toFixed(1)}%</ProbItem>
            </Probabilities>
          )}
        </ResultCard>
      )}
    </Container>
  );
};

export default MatchPredictor;