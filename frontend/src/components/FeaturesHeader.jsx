import React from 'react'
import { Container, Stack, Typography } from '@mui/material';

const FeaturesHeader = () => {
  return (
    <>
      <Stack sx={{
        px: { xs: 2, md: 30 }, // Less padding on mobile
        pt: 4, 
        pb: { xs: 6, md: 8 }, // Add bottom padding for spacing
      }}
        spacing={2}
      >
        <Typography variant='h3' align='center' sx={{
          fontFamily: 'Montserrat', 
          color: "white", 
          fontWeight: 'bold', 
          whiteSpace: { xs: 'normal', md: 'nowrap' }, // Allow wrapping on mobile
          fontSize: { xs: '1.8rem', md: '3rem' } // Smaller font on mobile
        }}>
            How BuildWise Works for You
        </Typography>
        {/* <Typography 
            variant="h6" 
            align="center"
            fontWeight="medium"
            sx={{ 
            color: 'grey', 
            fontFamily: 'Montserrat'
            }}
        >
            Filler filler filler filler Filler filler filler filler Filler filler filler filler Filler filler filler filler
        </Typography> */}

      </Stack>
    </>
  )
}

export default FeaturesHeader