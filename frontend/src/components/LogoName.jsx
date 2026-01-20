import React from 'react';
import { Stack, Typography } from '@mui/material';
import ConstructionIcon from '@mui/icons-material/Construction';

const LogoName = () => {
  return (
    <Stack 
      direction="row" 
      spacing={2} 
      alignItems="center" // Aligns items horizontally
    >
      <img src="/logo.jpeg" alt="Description" style={{ width: 70, height: 70 }}/>
      <Typography 
        variant="h4" 
        fontWeight={"bold"}
        sx={{ 
          color: '#1e1e1e', 
          fontFamily: "Montserrat",
          fontSize: { xs: '2rem', md: '2rem' }, // Smaller font on mobile
          whiteSpace: 'nowrap' // Prevent text wrapping
        }}
      >
        BuildWise AI
      </Typography>
    </Stack>
  );
};

export default LogoName;

// <ConstructionIcon fontSize="large" sx={{ color: '#1e1e1e' }} />