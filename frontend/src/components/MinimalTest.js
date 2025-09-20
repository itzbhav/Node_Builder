import React from 'react';
import { Container, Typography, Button, Box } from '@mui/material';
import { useNavigate } from 'react-router-dom';

const MinimalTest = () => {
  const navigate = useNavigate();

  const handleClick = () => {
    console.log('Button clicked!');
    alert('Navigation test - button works!');
    navigate('/');
  };

  return (
    <Container maxWidth="md" sx={{ py: 4 }}>
      <Typography variant="h4" sx={{ mb: 4, color: 'white' }}>
        Minimal Test Page
      </Typography>
      
      <Typography variant="body1" sx={{ mb: 4, color: 'white' }}>
        This is a minimal test to check if React is working properly.
      </Typography>
      
      <Box sx={{ display: 'flex', gap: 2 }}>
        <Button 
          variant="contained" 
          onClick={handleClick}
          sx={{ mb: 2 }}
        >
          Test Button
        </Button>
        
        <Button 
          variant="outlined" 
          onClick={() => navigate('/debug')}
          sx={{ mb: 2 }}
        >
          Go to Debug
        </Button>
      </Box>
    </Container>
  );
};

export default MinimalTest; 