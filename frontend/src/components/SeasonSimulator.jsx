import React, { useState } from 'react';
import { simulateSeason } from '../services/api';
import LeagueTable from './LeagueTable';
import styled from 'styled-components';

const Container = styled.div`
  max-width: 1000px;
  margin: 40px auto;
  padding: 30px;
  background: white;
  border-radius: 16px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
`;

const Title = styled.h2`
  color: #1a1a2e;
  margin-bottom: 20px;
  font-size: 28px;
  font-weight: 700;
  text-align: center;
`;

const Button = styled.button`
  padding: 14px 28px;
  background: linear-gradient(135deg, #0f3460 0%, #1a1a2e 100%);
  color: white;
  border: none;
  border-radius: 40px;
  font-size: 18px;
  font-weight: 600;
  cursor: pointer;
  display: block;
  margin: 0 auto 30px;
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

const LoadingText = styled.p`
  text-align: center;
  color: #666;
  font-size: 18px;
`;

const SeasonSimulator = () => {
  const [table, setTable] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSimulate = async () => {
    setLoading(true);
    setError('');
    try {
      const result = await simulateSeason();
      setTable(result.table);
    } catch (err) {
      setError('Failed to simulate season. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container>
      <Title>🏆 Season Simulator</Title>
      <Button onClick={handleSimulate} disabled={loading}>
        {loading ? 'Simulating...' : 'Simulate 2024/25 Season'}
      </Button>
      {error && <p style={{ color: 'red', textAlign: 'center' }}>{error}</p>}
      {loading && <LoadingText>Running simulations... ⏳</LoadingText>}
      {table.length > 0 && <LeagueTable table={table} />}
    </Container>
  );
};

export default SeasonSimulator;