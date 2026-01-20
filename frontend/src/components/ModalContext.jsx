import React, { createContext, useContext, useState } from 'react';
import { Modal, Box, Typography, TextField, Button, IconButton, Stack } from '@mui/material';
import CloseIcon from '@mui/icons-material/Close';
import CheckCircleIcon from '@mui/icons-material/CheckCircle';
import { addData } from '../firebase_functions'; // Import the Firebase addData function

// Create the context
const ModalContext = createContext();

export const ModalProvider = ({ children }) => {
  const [open, setOpen] = useState(false);
  const [submitted, setSubmitted] = useState(false);
  const [email, setEmail] = useState(''); // State for the email input

  const handleOpen = () => setOpen(true);

  const handleClose = () => {
    setOpen(false);
    setSubmitted(false);
    setEmail(''); // Reset the email input
  };

  const handleSubmit = async () => {
    try {
      // Call Firebase addData function with the email
      await addData(email);
      setSubmitted(true); // Show success message
    } catch (error) {
      console.error('Error submitting form:', error);
    }
  };

  return (
    <ModalContext.Provider value={{ handleOpen, handleClose }}>
      {children}

      {/* Modal Component */}
      <Modal open={open} onClose={handleClose}>
        <Box
          sx={{
            position: 'absolute',
            top: '50%',
            left: '50%',
            transform: 'translate(-50%, -50%)',
            width: 400,
            bgcolor: '#1e1e1e',
            boxShadow: 24,
            p: 4,
            borderRadius: 2,
          }}
        >
          <Stack direction="row" justifyContent="space-between" alignItems="center" sx={{ mb: 2 }}>
            <Typography variant="h6" sx={{ fontFamily: 'Montserrat', color: "white"}}>
              Schedule a Demo
            </Typography>
            <IconButton onClick={handleClose}>
              <CloseIcon sx={{color:"white"}} />
            </IconButton>
          </Stack>

          {!submitted ? (
            <>
              {/* Email Input Field */}
              <TextField
                fullWidth
                label="Email"
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)} // Update email state
                variant="outlined"
                sx={{
                  mb: 3,
                  '& .MuiInputLabel-root': { color: 'white' }, // Label color when not focused
                  '& .MuiInputLabel-root.Mui-focused': { color: 'white' }, // Label color when focused
                  '& .MuiOutlinedInput-root': {
                    '& fieldset': {
                      borderColor: 'white', // Border color
                    },
                    '&:hover fieldset': {
                      borderColor: 'white', // Border color on hover
                    },
                    '&.Mui-focused fieldset': {
                      borderColor: 'white', // Border color when focused
                    },
                  },
                  '& .MuiInputBase-input': {
                    color: 'white', // Text color
                  },
                }}
              />



              {/* Submit Button */}
              <Button
                variant="outlined"
                fullWidth
                onClick={handleSubmit} // Trigger handleSubmit
                sx={{
                  backgroundColor: '#1e1e1e',
                  color: 'white',
                  borderRadius: 2,
                  borderColor: "#f7b954", 
                  textTransform: 'none',
                  fontFamily: 'Montserrat',
                }}
              >
                Submit
              </Button>
            </>
          ) : (
            <Stack alignItems="center" spacing={2}>
              <CheckCircleIcon sx={{ color: '#4caf50', fontSize: 48 }} />
              <Typography variant="h6" color="white" sx={{ fontFamily: 'Montserrat' }}>
                Success! Your demo has been scheduled.
              </Typography>
            </Stack>
          )}
        </Box>
      </Modal>
    </ModalContext.Provider>
  );
};

// Custom hook to use the context
export const useModal = () => useContext(ModalContext);
