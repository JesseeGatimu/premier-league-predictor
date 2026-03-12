import React from 'react';
import styled from 'styled-components';

const TableWrapper = styled.div`
  overflow-x: auto;
  border-radius: 12px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
`;

const StyledTable = styled.table`
  width: 100%;
  border-collapse: collapse;
  background: white;
  min-width: 800px;
`;

const Th = styled.th`
  background: #0f3460;
  color: white;
  padding: 15px 10px;
  font-weight: 600;
  text-align: center;
  &:first-child { border-radius: 12px 0 0 0; }
  &:last-child { border-radius: 0 12px 0 0; }
`;

const Td = styled.td`
  padding: 12px 10px;
  text-align: center;
  border-bottom: 1px solid #e0e0e0;
`;

const Tr = styled.tr`
  &:hover {
    background: #f5f5f5;
  }
  &:last-child td {
    border-bottom: none;
  }
`;

const Position = styled(Td)`
  font-weight: bold;
  background: ${props => props.$pos === 1 ? '#ffd700' : props.$pos <= 4 ? '#87CEEB' : props.$pos >= 18 ? '#ffcccb' : 'transparent'};
`;

const TeamName = styled(Td)`
  font-weight: 600;
  text-align: left;
`;

const LeagueTable = ({ table }) => {
  return (
    <TableWrapper>
      <StyledTable>
        <thead>
          <tr>
            <Th>Pos</Th>
            <Th>Team</Th>
            <Th>P</Th>
            <Th>W</Th>
            <Th>D</Th>
            <Th>L</Th>
            <Th>GF</Th>
            <Th>GA</Th>
            <Th>GD</Th>
            <Th>Pts</Th>
          </tr>
        </thead>
        <tbody>
          {table.map((team, index) => {
            const pos = index + 1;
            return (
              <Tr key={team.team}>
                <Position $pos={pos}>{pos}</Position>
                <TeamName>{team.team}</TeamName>
                <Td>{team.played}</Td>
                <Td>{team.wins}</Td>
                <Td>{team.draws}</Td>
                <Td>{team.losses}</Td>
                <Td>{team.goals_for}</Td>
                <Td>{team.goals_against}</Td>
                <Td>{team.goal_diff}</Td>
                <Td><strong>{team.points}</strong></Td>
              </Tr>
            );
          })}
        </tbody>
      </StyledTable>
    </TableWrapper>
  );
};

export default LeagueTable;