import React from 'react';
import { Box } from '@mui/material';
import FeaturesIcon from './FeaturesIcon';
import ConstructionIcon from '@mui/icons-material/Construction';
import EmojiObjectsIcon from '@mui/icons-material/EmojiObjects';
import AutorenewIcon from '@mui/icons-material/Autorenew';
import InsightsIcon from '@mui/icons-material/Insights';

const AllFeaturesIcon = () => {
  return (
    <Box
      sx={{
        display: 'grid',
        gridTemplateColumns: { xs: '1fr', md: 'repeat(2, 1fr)' }, // Single column on mobile, 2 columns on desktop
        gap: { xs: '20px', md: '0px' }, // More spacing on mobile
        justifyItems: 'center', // Center items horizontally
        alignItems: 'center', // Center items vertically
        ml: { xs: 2, md: 15 }, // Less margin on mobile
        mr: { xs: 2, md: 15 }
      }}
    >
      <FeaturesIcon 
        title="Check compliance" 
        description="Identify whether plans meet local regulations, including zoning laws, building codes, and permit requirements."
        icon={<ConstructionIcon fontSize="large" sx={{ color: '#f7b954' }} />}
      />
      <FeaturesIcon 
        title="Understand issues" 
        description="Highlight specific violations and provide actionable insights into why plans fail."
        icon={<InsightsIcon fontSize="large" sx={{ color: '#f7b954' }} />}
      />
      <FeaturesIcon 
        title="Find solutions" 
        description="Suggest alternative approaches with visual diagrams to address compliance gaps."
        icon={<EmojiObjectsIcon fontSize="large" sx={{ color: '#f7b954' }} />}
      />
      <FeaturesIcon 
        title="Iterate plans" 
        description="Enable users to revise and recheck their plans within minutes, ensuring compliance before formal submission."
        icon={<AutorenewIcon fontSize="large" sx={{ color: '#f7b954' }} />}
      />
    </Box>
  );
};

export default AllFeaturesIcon;
