import React from 'react';
import { Stack, Typography, Box } from '@mui/material';
import PricingCard from './PricingCard';

const AllPricingCard = () => {
  return (
    <Box sx={{ textAlign: 'center', width: '100%' }}> {/* Added centering container */}
      <Typography variant="h3" sx={{ fontFamily: 'Montserrat', pt: 10, color: "white", fontWeight: 'bold' }}>
        Pricing
      </Typography>
      <Stack 
        direction="row" 
        justifyContent="center"  // Center horizontally
        alignItems="center"     // Center vertically (if needed)
        spacing={2} 
        sx={{ mt: 4 }}
      >
        <PricingCard 
          heading="BuildWise AI" 
          subheading="$49.99 user/month" 
          tagline="Access BuildWise AI - the ultimate compliance solution for construction." 
          features={[
            "Extensive Regulation Search",
            "AI-Driven Insights",
            "Recommendations to meet regulations",
            "Secure Data Storage",
            "24/7 Support"
          ]}
          sx={{ borderColor: '#f7b954', borderWidth: '3px' }}
        />
      </Stack>
    </Box>
  );
};

export default AllPricingCard;
