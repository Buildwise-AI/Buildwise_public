import React from 'react';
import { Button } from '@mui/material';
import { useModal } from './ModalContext'; // Import the context

const ScheduleDemoButton = ({ sx, ...props }) => {
  const { handleOpen } = useModal(); // Access the open function from context

  return (
    <Button 
      variant="outlined" 
      onClick={handleOpen} // Trigger the modal on click
      
      sx={{ 
        color: 'white', 
        textTransform: 'none', 
        fontFamily: "Montserrat",
        fontWeight: 'bold',
        '&:hover': { backgroundColor: '#000000' }, 
        borderColor: '#f7b954', 
        borderWidth: '3px',
        ...sx // Merge additional styles passed as props
        
      }} 
      {...props} // Spread other props
    >
      Schedule a Demo
    </Button>
  );
};

export default ScheduleDemoButton;
