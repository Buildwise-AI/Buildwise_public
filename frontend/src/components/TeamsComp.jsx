import React from 'react'
import { Box, Container, Stack, Typography } from '@mui/material';
import TempFeatureIcon from './TempFeatureIcon';

const TeamsComp = () => {
  return (
    <>
      <Stack direction="column" justifyContent={"center"} alignItems={"center"} spacing={8} sx={{pt:10}}>
      <Box 
        sx={{ 
            textAlign: 'center', 
            maxWidth: '800px', 
            margin: '0 auto', 
        }}
        >
        <Typography 
            variant="h3" 
            sx={{ 
            mb: 2,
            fontFamily: 'Montserrat'
            }}
        >
            Filler filler filler filler
        </Typography>
        <Typography 
            variant="body1" 
            sx={{ 
            color: 'grey.700', 
            lineHeight: 1.6, 
            fontFamily: 'Montserrat'
            }}
        >
            Filler filler filler fillerFiller filler filler filler Filler filler filler fillerFiller filler filler fillerFiller filler filler filler
            Filler filler filler fillerFiller filler filler fillerFiller filler filler fillerFiller filler filler fillerFiller filler filler filler
        </Typography>
        </Box>
        <Stack direction="row" alignItems={"center"} spacing={4}>
            <TempFeatureIcon/>
            <TempFeatureIcon/>
            <TempFeatureIcon/>
        </Stack>
      </Stack>
    </>
  )
}

export default TeamsComp
