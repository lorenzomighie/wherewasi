import React from 'react';
import { Box, Typography } from '@mui/material';

export const Profile: React.FC = () => {
  return (
    <Box>
      <Typography variant="h4" component="h1" gutterBottom>
        Il Mio Profilo
      </Typography>
      <Typography variant="body1">
        Pagina del profilo utente (da implementare)
      </Typography>
    </Box>
  );
};