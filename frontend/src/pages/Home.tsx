import React from 'react';
import { Box, Typography, Grid, Card, CardMedia, CardContent } from '@mui/material';
import { useQuery } from 'react-query';
import { tmdbApi } from '../services/api';

export const Home: React.FC = () => {
  const { data: trendingMovies } = useQuery(
    'trending-movies',
    () => tmdbApi.getTrending('movie', 'week'),
    { enabled: false } // Disabilito per ora senza API key
  );

  const { data: trendingTV } = useQuery(
    'trending-tv',
    () => tmdbApi.getTrending('tv', 'week'),
    { enabled: false } // Disabilito per ora senza API key
  );

  return (
    <Box>
      <Typography variant="h3" component="h1" gutterBottom>
        Benvenuto in My Media Portal
      </Typography>
      
      <Typography variant="h5" component="h2" gutterBottom sx={{ mt: 4 }}>
        Film di Tendenza
      </Typography>
      <Grid container spacing={3}>
        {/* Placeholder per ora */}
        {[1, 2, 3, 4].map((item) => (
          <Grid item xs={12} sm={6} md={3} key={item}>
            <Card>
              <CardMedia
                component="div"
                sx={{
                  height: 300,
                  backgroundColor: 'grey.300'
                }}
              />
              <CardContent>
                <Typography gutterBottom variant="h6" component="div">
                  Film di Esempio {item}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Descrizione del film...
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      <Typography variant="h5" component="h2" gutterBottom sx={{ mt: 4 }}>
        Serie TV di Tendenza
      </Typography>
      <Grid container spacing={3}>
        {[1, 2, 3, 4].map((item) => (
          <Grid item xs={12} sm={6} md={3} key={item}>
            <Card>
              <CardMedia
                component="div"
                sx={{
                  height: 300,
                  backgroundColor: 'grey.300'
                }}
              />
              <CardContent>
                <Typography gutterBottom variant="h6" component="div">
                  Serie TV {item}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Descrizione della serie...
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
};