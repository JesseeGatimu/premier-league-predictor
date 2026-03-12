import React from 'react';
import styled from 'styled-components';
import MatchPredictor from './components/MatchPredictor';
import SeasonSimulator from './components/SeasonSimulator';

const AppContainer = styled.div`
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 40px 20px;
`;

const Header = styled.header`
  text-align: center;
  color: white;
  margin-bottom: 40px;
`;

const Title = styled.h1`
  font-size: 3.5em;
  margin: 0;
  text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
  font-weight: 800;
`;

const Subtitle = styled.p`
  font-size: 1.3em;
  opacity: 0.9;
  margin-top: 10px;
`;

const Content = styled.main`
  max-width: 1200px;
  margin: 0 auto;
`;

const Section = styled.section`
  margin-bottom: 50px;
`;

function App() {
  return (
    <AppContainer>
      <Header>
        <Title>🏆 Premier League Predictor</Title>
        <Subtitle>AI-powered match predictions & season simulations</Subtitle>
      </Header>
      
      <Content>
        <Section>
          <MatchPredictor />
        </Section>
        
        <Section>
          <SeasonSimulator />
        </Section>
      </Content>
    </AppContainer>
  );
}

export default App;