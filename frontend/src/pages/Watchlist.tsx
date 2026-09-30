import React from 'react';
import { Box, Typography } from '@mui/material';

export const Watchlist: React.FC = () => {
  return (
    <Box>
      <Typography variant="h4" component="h1" gutterBottom>
        La Mia Watchlist
      </Typography>
      <Typography variant="body1">
        Lista dei film e serie TV da guardare (da implementare)
      </Typography>
    </Box>
  );
};