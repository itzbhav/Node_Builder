import React from 'react';
import { Container, Typography, Box, Button } from '@mui/material';
import { useNavigate } from 'react-router-dom';

const SimplePage = ({ title, path }) => {
  const navigate = useNavigate();

  return (
    <Container maxWidth="md" sx={{ py: 4 }}>
      <Typography variant="h3" sx={{ mb: 4, color: 'white' }}>
        {title}
      </Typography>
      
      <Typography variant="body1" sx={{ mb: 4, color: 'white' }}>
        This is a simple test page for: {path}
      </Typography>
      
      <Box sx={{ display: 'flex', gap: 2 }}>
        <Button 
          variant="contained" 
          onClick={() => navigate('/')}
        >
          Back to Dashboard
        </Button>
        
        <Button 
          variant="outlined" 
          onClick={() => navigate('/test-nav')}
        >
          Test Navigation
        </Button>
      </Box>
    </Container>
  );
};

export default SimplePage; 