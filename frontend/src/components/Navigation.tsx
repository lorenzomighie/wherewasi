import React from 'react';
import { Box, Button } from '@mui/material';
import { Link, useLocation } from 'react-router-dom';

export const Navigation: React.FC = () => {
  const location = useLocation();

  const isActive = (path: string) => location.pathname === path;

  return (
    <Box sx={{ display: 'flex', gap: 2 }}>
      <Button 
        color="inherit" 
        component={Link} 
        to="/"
        sx={{ fontWeight: isActive('/') ? 'bold' : 'normal' }}
      >
        Home
      </Button>
      <Button 
        color="inherit" 
        component={Link} 
        to="/search"
        sx={{ fontWeight: isActive('/search') ? 'bold' : 'normal' }}
      >
        Cerca
      </Button>
      <Button 
        color="inherit" 
        component={Link} 
        to="/watchlist"
        sx={{ fontWeight: isActive('/watchlist') ? 'bold' : 'normal' }}
      >
        Watchlist
      </Button>
      <Button 
        color="inherit" 
        component={Link} 
        to="/profile"
        sx={{ fontWeight: isActive('/profile') ? 'bold' : 'normal' }}
      >
        Profilo
      </Button>
    </Box>
  );
};