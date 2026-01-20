import React from 'react';
import { Box, Stack, Typography } from '@mui/material';

const FeaturesIcon = ({ title, description, icon }) => {
  return (
    <Box 
      sx={{ 
        textAlign: 'center', 
        width: { xs: '100%', md: '300px' }, // Full width on mobile, fixed width on desktop
        maxWidth: '300px', // Prevent cards from getting too wide
        p: { xs: 2, md: 3 }, // Less padding on mobile
        m: { xs: 1, md: 2 }, // Less margin on mobile
        borderRadius: 2,
        bgcolor: "#1e1e1e",
      }}
    >
      <Stack direction="column" alignItems="center" spacing={2}>
        <Box 
          sx={{ 
            width: 50, 
            height: 50, 
            bgcolor: '#1e1e1e', 
            borderRadius: '25%', 
            display: 'flex', 
            alignItems: 'center', 
            justifyContent: 'center', 
            fontFamily: 'Montserrat'
          }}
        >
          {icon} 
        </Box>
        <Typography fontWeight="bold" variant="h5" sx={{
          fontFamily: 'Montserrat', 
          color: "white",
          fontSize: { xs: '1.2rem', md: '1.5rem' } // Smaller font on mobile
        }}>
          {title}
        </Typography>
        <Typography variant="p" color="textSecondary" sx={{
          fontFamily: 'Montserrat', 
          color: "white",
          fontSize: { xs: '0.9rem', md: '1rem' }, // Smaller font on mobile
          lineHeight: 1.4
        }}>
           {description}
        </Typography>
      </Stack>
    </Box>
  );
};

export default FeaturesIcon;
