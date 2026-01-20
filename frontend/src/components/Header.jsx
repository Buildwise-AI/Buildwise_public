import React from 'react';
import { Box, Stack, Typography, Button } from '@mui/material';
import { useModal } from './ModalContext';

const Header = () => {
  const { handleOpen } = useModal();

  return (
    <Box sx={{ 
      position: 'relative',
      minHeight: '100vh',
      display: 'flex',
      flexDirection: 'column',
      justifyContent: { xs: 'flex-start', md: 'center' }, // Start from top on mobile, center on desktop
      alignItems: 'center',
      background: '#0B0B0B',
      overflow: 'hidden',
      pt: { xs: 4, md: 0 } // Small top padding on mobile to push content down from nav
    }}>
      {/* Background overlay */}
      <Box sx={{
        position: 'absolute',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        background: `
          linear-gradient(rgba(0,0,0,0.3), rgba(0,0,0,0.3)),
          url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grid" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M 10 0 L 0 0 0 10" fill="none" stroke="%23FFC52D" stroke-width="0.5" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grid)"/></svg>')
        `,
        backgroundSize: 'cover',
        zIndex: 0
      }} />

      {/* Rocket Badge */}
      <Box sx={{
        position: 'absolute',
        top: { xs: '80px', md: '100px' },
        left: { xs: '20px', md: '50px' },
        backgroundColor: 'rgba(247, 185, 84, 0.1)',
        border: '1px solid rgba(247, 185, 84, 0.3)',
        borderRadius: '20px',
        height: '40px',
        padding: '0 16px',
        display: { xs: 'none', md: 'flex' }, // Hide on mobile, show on desktop
        alignItems: 'center',
        gap: '8px',
        zIndex: 3
      }}>
        <Typography sx={{ color: '#ff4444', fontSize: '16px' }}>🚀</Typography>
        <Typography sx={{ 
          color: '#f7b954', 
          fontSize: '14px',
          fontFamily: 'Montserrat',
          fontWeight: '500'
        }}>
          Revolutionizing Construction with AI
        </Typography>
      </Box>


      {/* Main Content */}
      <Stack 
        spacing={4} 
        alignItems="center" 
        sx={{ 
          zIndex: 2,
          maxWidth: '900px',
          textAlign: 'center',
          px: 4,
          position: 'relative',
          py: 4
        }}
      >
        {/* Main Headline */}
        <Typography 
          variant="h2" 
          sx={{ 
            color: 'white', 
            fontFamily: 'Montserrat',
            fontWeight: '800',
            fontSize: 'clamp(36px, 6vw, 72px)',
            lineHeight: 1.05,
            textShadow: '0 2px 4px rgba(0,0,0,0.3)'
          }}
        >
          Introducing BuildWise:{' '}
          <Box component="span" sx={{ color: '#f7b954' }}>
            AI-Powered
          </Box>{' '}
          Construction Compliance
        </Typography>

        {/* Sub-headline */}
        <Typography 
          variant="h6" 
          sx={{ 
            color: 'rgba(255,255,255,0.85)', 
            fontFamily: 'Montserrat',
            fontWeight: '500',
            fontSize: '20px',
            maxWidth: '820px',
            textShadow: '0 1px 2px rgba(0,0,0,0.3)'
          }}
        >
          Streamline permit approvals and ensure building code compliance, saving your team weeks while preventing costly errors and re-submissions.
        </Typography>

        {/* Buttons */}
        <Stack 
          direction={{ xs: 'column', md: 'row' }} 
          spacing={{ xs: '12px', md: '16px' }} 
          sx={{ mt: 3 }}
        >
          <Button
            onClick={handleOpen}
            sx={{
              backgroundColor: '#f7b954',
              color: '#0B0B0B',
              fontFamily: 'Montserrat',
              fontWeight: '600',
              fontSize: '16px',
              height: '56px',
              padding: '0 32px',
              borderRadius: '12px',
              textTransform: 'none',
              boxShadow: '0 4px 15px rgba(247, 185, 84, 0.3)',
              '&:hover': {
                backgroundColor: '#f7b954',
                transform: 'translateY(-3px)',
                boxShadow: '0 8px 25px rgba(247, 185, 84, 0.4)'
              },
              transition: 'all 0.3s ease',
              display: 'flex',
              alignItems: 'center',
              gap: '10px'
            }}
          >
            Schedule a Demo
            <Typography sx={{ fontSize: '20px' }}>→</Typography>
          </Button>

          <Button
            onClick={() => window.open('https://buildwise-chat.vercel.app/', '_blank')}
            sx={{
              backgroundColor: 'transparent',
              color: 'white',
              border: '2px solid #f7b954',
              fontFamily: 'Montserrat',
              fontWeight: '600',
              fontSize: '16px',
              height: '56px',
              padding: '0 32px',
              borderRadius: '12px',
              textTransform: 'none',
              boxShadow: '0 4px 15px rgba(247, 185, 84, 0.1)',
              '&:hover': {
                backgroundColor: 'rgba(247, 185, 84, 0.1)',
                transform: 'translateY(-3px)',
                boxShadow: '0 8px 25px rgba(247, 185, 84, 0.2)'
              },
              transition: 'all 0.3s ease'
            }}
          >
            Try Free IBC Model
          </Button>
        </Stack>
      </Stack>
    </Box>
  );
};

export default Header;