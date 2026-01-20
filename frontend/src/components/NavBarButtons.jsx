import React from 'react'
import { Stack, Box, Button, Typography } from '@mui/material';
import ScheduleDemoButton from './ScheduleDemoButton';

const NavBarButtons = () => {
    const handleScroll = (sectionId) => {
        const section = document.getElementById(sectionId);
        if (section) {
            section.scrollIntoView({ behavior: 'smooth' }); // Smooth scrolling to the section
        }
    };
  return (
    <Stack 
      direction="row" 
      justifyContent={"center"} 
      alignItems={"center"} 
      spacing={4}
      sx={{ display: { xs: 'none', md: 'flex' } }} // Hide on mobile, show on desktop
    >
        
        <Typography variant="h6" fontWeight="bold" sx={{fontFamily: 'Montserrat', color: "black", cursor: 'pointer'}} onClick={() => handleScroll('features')}>
            Features 
        </Typography>
        <Typography variant="h6" fontWeight="bold" sx={{fontFamily: 'Montserrat', color: "black", cursor: 'pointer'}} onClick={() => handleScroll('faq')}>
            FAQ 
        </Typography>
        <ScheduleDemoButton sx={{backgroundColor: '#1e1e1e'}}/>
    </Stack>
  )
}

export default NavBarButtons
