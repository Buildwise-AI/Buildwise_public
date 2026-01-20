import React from 'react';
import { Box, Stack, Typography } from '@mui/material';

const StatisticsSection = () => {
  const stats = [
    {
      number: 'Weeks',
      description: 'Saved on Approvals'
    },
    {
      number: '90%',
      description: 'Fewer Re-submissions'
    },
    {
      number: '24/7',
      description: 'Code Compliance'
    }
  ];

  return (
    <Box sx={{
      backgroundColor: '#0B0B0B',
      padding: { xs: '60px 20px', md: '80px 40px' },
      display: 'flex',
      justifyContent: 'center',
      borderTop: '1px solid rgba(255,255,255,0.06)'
    }}>
      <Stack 
        direction={{ xs: 'column', md: 'row' }} 
        spacing={{ xs: 6, md: 8 }} // Increased mobile spacing from 4 to 6
        alignItems="center"
        sx={{ maxWidth: '1200px', width: '100%' }}
      >
        {stats.map((stat, index) => (
          <Box 
            key={index}
            sx={{ 
              textAlign: 'center',
              flex: 1,
              minWidth: '200px'
            }}
          >
            <Typography 
              sx={{ 
                color: '#f7b954',
                fontSize: { xs: '3rem', md: '4rem' },
                fontFamily: 'Montserrat',
                fontWeight: '700',
                lineHeight: 1,
                mb: 1
              }}
            >
              {stat.number}
            </Typography>
            <Typography 
              sx={{ 
                color: 'rgba(255,255,255,0.7)',
                fontSize: { xs: '1.1rem', md: '1.3rem' },
                fontFamily: 'Montserrat',
                fontWeight: '500'
              }}
            >
              {stat.description}
            </Typography>
          </Box>
        ))}
      </Stack>
    </Box>
  );
};

export default StatisticsSection;
