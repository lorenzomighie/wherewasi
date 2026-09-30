import React, { useState } from 'react';
import { 
  Box, 
  TextField, 
  Button, 
  Typography, 
  Grid, 
  Card, 
  CardMedia, 
  CardContent,
  Tabs,
  Tab
} from '@mui/material';

interface TabPanelProps {
  children?: React.ReactNode;
  index: number;
  value: number;
}

function TabPanel(props: TabPanelProps) {
  const { children, value, index, ...other } = props;
  return (
    <div
      role="tabpanel"
      hidden={value !== index}
      {...other}
    >
      {value === index && <Box sx={{ p: 3 }}>{children}</Box>}
    </div>
  );
}

export const Search: React.FC = () => {
  const [query, setQuery] = useState('');
  const [tabValue, setTabValue] = useState(0);

  const handleSearch = () => {
    // TODO: Implementare la ricerca
    console.log('Cercando:', query);
  };

  const handleTabChange = (event: React.SyntheticEvent, newValue: number) => {
    setTabValue(newValue);
  };

  return (
    <Box>
      <Typography variant="h4" component="h1" gutterBottom>
        Cerca Film e Serie TV
      </Typography>
      
      <Box sx={{ display: 'flex', gap: 2, mb: 4 }}>
        <TextField
          fullWidth
          label="Cerca film o serie TV..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
        />
        <Button variant="contained" onClick={handleSearch}>
          Cerca
        </Button>
      </Box>

      <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
        <Tabs value={tabValue} onChange={handleTabChange}>
          <Tab label="Film" />
          <Tab label="Serie TV" />
        </Tabs>
      </Box>

      <TabPanel value={tabValue} index={0}>
        <Grid container spacing={3}>
          {/* Placeholder risultati film */}
          <Grid item xs={12}>
            <Typography variant="body1" color="text.secondary">
              Inserisci un termine di ricerca per trovare film
            </Typography>
          </Grid>
        </Grid>
      </TabPanel>

      <TabPanel value={tabValue} index={1}>
        <Grid container spacing={3}>
          {/* Placeholder risultati serie TV */}
          <Grid item xs={12}>
            <Typography variant="body1" color="text.secondary">
              Inserisci un termine di ricerca per trovare serie TV
            </Typography>
          </Grid>
        </Grid>
      </TabPanel>
    </Box>
  );
};