import React from 'react';
import { Box, Stack, Typography } from '@mui/material';
import ConstructionIcon from '@mui/icons-material/Construction';

const TempFeatureIcon = ({ title, description }) => {
  return (
      <Stack direction="column" alignItems="center" spacing={2}>
        <Stack direction="row" alignItems="center" spacing={2}>
            <Box 
            sx={{ 
                width: 30, 
                height: 30, 
                bgcolor: '#e3f2fd', 
                borderRadius: '25%', 
                display: 'flex', 
                alignItems: 'center', 
                justifyContent: 'center' 
            }}
            >
            <ConstructionIcon fontSize="medium" sx={{ color: 'blue' }} />
            </Box>
            <Typography fontWeight="bold" variant="h7" sx={{fontFamily: 'Montserrat'}}>
              {title} 
            </Typography>
        </Stack>
        <Typography align="center" variant="body2" color="textSecondary" sx={{fontFamily: 'Montserrat'}}>
           {description}
        </Typography>
      </Stack>
  );
};

export default TempFeatureIcon;
