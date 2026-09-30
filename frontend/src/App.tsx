import React from 'react';
import { Routes, Route } from 'react-router-dom';
import { Container, AppBar, Toolbar, Typography, Box } from '@mui/material';
import { Home } from './pages/Home';
import { Search } from './pages/Search';
import { MediaDetail } from './pages/MediaDetail';
import { Profile } from './pages/Profile';
import { Watchlist } from './pages/Watchlist';
import { Navigation } from './components/Navigation';

function App() {
  return (
    <Box sx={{ flexGrow: 1 }}>
      <AppBar position="static">
        <Toolbar>
          <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
            My Media Portal
          </Typography>
          <Navigation />
        </Toolbar>
      </AppBar>

      <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/search" element={<Search />} />
          <Route path="/media/:type/:id" element={<MediaDetail />} />
          <Route path="/profile" element={<Profile />} />
          <Route path="/watchlist" element={<Watchlist />} />
        </Routes>
      </Container>
    </Box>
  );
}

export default App;