import React, { useState } from 'react';
import { Box, Typography, Stack, IconButton, Collapse } from '@mui/material';
import AddIcon from '@mui/icons-material/Add';
import CloseIcon from '@mui/icons-material/Close';

const FAQBar = () => {
  const [expandedIndex, setExpandedIndex] = useState(null);

  const faqs = [
    {
      question: 'How does BuildWise AI ensure compliance with building codes?',
      answer:
        'BuildWise AI uses advanced AI algorithms trained on zoning laws, permit requirements, and building codes to analyze uploaded plans and detect potential compliance issues. It provides detailed reports and suggestions to help users meet requirements before submission.',
    },
    {
        question: 'Can BuildWise AI make changes to my plans automatically?',
        answer:
          'No, BuildWise AI does not alter plans directly. Instead, it highlights errors and provides actionable suggestions with visual references, allowing users to make informed edits.',
    },
    {
        question: 'Does BuildWise AI work without supervision?',
        answer:
          'No, BuildWise AI is designed as a decision-support tool. While it automates compliance checks and analysis, user oversight is required to approve changes and finalize submissions.',
    },
  ];

  const toggleExpand = (index) => {
    setExpandedIndex(index === expandedIndex ? null : index);
  };

  return (
    <Box sx={{ 
      display: 'flex', 
      flexDirection: { xs: 'column', md: 'row' }, // Stack vertically on mobile
      justifyContent: 'space-between', 
      p: { xs: 2, md: 4 }, // Less padding on mobile
      pt: { xs: 4, md: 10 }
    }}>
      {/* Left Section */}
      <Box sx={{ 
        maxWidth: { xs: '100%', md: '40%' }, // Full width on mobile
        mb: { xs: 3, md: 0 } // Add margin bottom on mobile
      }}>
        <Typography variant="h4" fontWeight="bold" sx={{ 
          mb: 1, 
          fontFamily: 'Montserrat', 
          color: "white",
          fontSize: { xs: '1.5rem', md: '2rem' } // Smaller font on mobile
        }}>
          Frequently asked questions
        </Typography>
        <Typography variant="body1" color="textSecondary" sx={{
          fontFamily: 'Montserrat', 
          color: "white",
          fontSize: { xs: '0.9rem', md: '1rem' } // Smaller font on mobile
        }}>
          Answers to commonly asked questions about our platform.
        </Typography>
      </Box>

      {/* Right Section */}
      <Box sx={{ 
        maxWidth: { xs: '100%', md: '55%' } // Full width on mobile
      }}>
        <Stack spacing={2}>
          {faqs.map((faq, index) => (
            <Box key={index}>
              <Box
                sx={{
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  fontFamily: 'Montserrat'
                }}
              >
                <Typography
                  variant="body1"
                  sx={{ color: 'white', cursor: 'pointer', fontFamily: 'Montserrat' }}
                  onClick={() => toggleExpand(index)}
                >
                  {faq.question}
                </Typography>
                <IconButton onClick={() => toggleExpand(index)} sx={{ color: '#f7b954', fontFamily: 'Montserrat' }}>
                  {expandedIndex === index ? <CloseIcon /> : <AddIcon />}
                </IconButton>
              </Box>
              <Collapse in={expandedIndex === index}>
                <Typography variant="body2" color="textSecondary" sx={{ mt: 2, fontFamily: 'Montserrat', color: "white"  }}>
                  {faq.answer}
                </Typography>
              </Collapse>
            </Box>
          ))}
        </Stack>
      </Box>
    </Box>
  );
};

export default FAQBar;
