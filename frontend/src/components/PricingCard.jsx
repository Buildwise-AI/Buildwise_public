import React from 'react';
import { Box, Typography, Button, List, ListItem, ListItemIcon, ListItemText } from '@mui/material';
import CheckIcon from '@mui/icons-material/Check';
import { useModal } from './ModalContext'; // Import the modal context

const PricingCard = ({ 
  heading, 
  subheading, 
  tagline, 
  features, 
  sx = {}, // Default to an empty object
  ...props 
}) => {
  const { handleOpen } = useModal(); // Access the modal's open function

  return (
    <Box
      sx={{
        maxWidth: 400,
        margin: '0 auto',
        p: 4,
        border: '2px solid white', // Add a white border with thickness
        borderRadius: 2,
        boxShadow: 3,
        textAlign: 'center',
        ...sx, // Merge external sx styles with local styles
      }}
      {...props} // Spread other props
    >
      {/* Title */}
      <Typography variant="h4" fontWeight="bold" sx={{ mb: 1, fontFamily: 'Montserrat', color: "white" }}>
        {heading} {/* Dynamic Heading */}
      </Typography>

      {/* Subheading */}
      <Typography variant="h5" fontWeight="medium" sx={{ mb: 1, fontFamily: 'Montserrat', color: "white" }}>
        {subheading} {/* Dynamic Subheading */}
      </Typography>

      {/* Tagline */}
      <Typography variant="body2" sx={{ mb: 3, fontFamily: 'Montserrat', color: "white" }}>
        {tagline} {/* Dynamic Tagline */}
      </Typography>

      {/* Button */}
      {/* <Button
        variant="outlined"
        size="large"
        onClick={handleOpen} // Open the modal on click
        sx={{
          color: 'white',
          borderRadius: 2,
          mb: 3,
          py: 1.5,
          px: 4,
          textTransform: 'none',
          fontFamily: 'Montserrat',
        }}
      >
        Schedule a Demo
      </Button> */}

      {/* Feature List */}
      <List sx={{ textAlign: 'left' }}>
        {features.map((feature, index) => (
          <ListItem key={index} disablePadding>
            <ListItemIcon>
              <CheckIcon sx={{ color: '#4caf50' }} />
            </ListItemIcon>
            <ListItemText
              primary={feature} 
              primaryTypographyProps={{ sx: { fontFamily: 'Montserrat', color: "white" } }}
            />
          </ListItem>
        ))}
      </List>
    </Box>
  );
};

export default PricingCard;
