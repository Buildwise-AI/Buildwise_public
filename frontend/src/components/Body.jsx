import React from 'react';
import { Container, Stack, Typography, Divider } from '@mui/material';
import Header from './Header';
import StatisticsSection from './StatisticsSection';
import TotalFeatures from './TotalFeatures';
import TeamsComp from './TeamsComp';
// import AllPricingCard from './AllPricingCard'; // Commented out for later use
import FAQBar from './FAQBar';
import ScheduleDemoButton from './ScheduleDemoButton';

const Body = () => {
  return (
    <>
      <Header />
      <StatisticsSection />
      
      <Container sx={{ p: 8 }}>
        <Stack 
          direction="column" 
          justifyContent="center" 
          alignItems="center"
          spacing={5}
        >
          <section id="features">
            <TotalFeatures />
          </section>

          {/* Pricing section - commented out for now */}
          {/* <section id="pricing">
            <AllPricingCard />
          </section> */}

          {/* Schedule Demo Button - commented out for now */}
          {/* <ScheduleDemoButton /> */}

          <section id="faq">
            <FAQBar />
          </section>
        </Stack>
      </Container>
    </>
  );
};

export default Body;