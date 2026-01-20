import React from 'react';
import { Stack, Box, Button } from '@mui/material';
import LogoName from './LogoName';
import ScheduleDemoButton from './ScheduleDemoButton';
import NavBarButtons from './NavBarButtons';

const NavBar = () => {
    return (
        <Box 
            sx={{ 
                bgcolor: ' #f7b954', // #03a9f4
                p: 1.5,       // General padding
                px: 8       // Adds extra left and right padding
            }}
        > 
            <Stack
                direction="row"
                justifyContent={{
                    xs: 'center', // Center LogoName on small screens
                    sm: 'space-between', // Space between on larger screens
                }}
                alignItems="center"
            >
                <LogoName />
                <NavBarButtons/>
            </Stack>
        </Box>
    );
};

export default NavBar;
/*
<LogoName />
                <NavBarButtons/>
                <ScheduleDemoButton sx={{backgroundColor: '#1e1e1e'}}/> */ 