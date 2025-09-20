import React from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { Box, Button, Typography, Container } from '@mui/material';

const TestNavigation = () => {
  const navigate = useNavigate();
  const location = useLocation();

  return (
    <Container maxWidth="md" sx={{ py: 4 }}>
      <Typography variant="h4" sx={{ mb: 4, color: 'white' }}>
        Navigation Test Page
      </Typography>
      
      <Typography variant="body1" sx={{ mb: 3, color: 'white' }}>
        Current Location: {location.pathname}
      </Typography>
      
      <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
        <Button 
          variant="contained" 
          onClick={() => navigate('/')}
          sx={{ mb: 2 }}
        >
          Go to Dashboard
        </Button>
        
        <Button 
          variant="contained" 
          onClick={() => navigate('/builder')}
          sx={{ mb: 2 }}
        >
          Go to Builder
        </Button>
        
        <Button 
          variant="contained" 
          onClick={() => navigate('/tester')}
          sx={{ mb: 2 }}
        >
          Go to Tester
        </Button>
        
        <Button 
          variant="contained" 
          onClick={() => navigate('/review')}
          sx={{ mb: 2 }}
        >
          Go to Review
        </Button>
      </Box>
    </Container>
  );
};

export default TestNavigation; 