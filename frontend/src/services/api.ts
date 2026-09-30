import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// TMDB API functions
export const tmdbApi = {
  searchMovies: (query: string, page = 1) =>
    apiClient.get(`/tmdb/search/movie?query=${encodeURIComponent(query)}&page=${page}`),
  
  searchTV: (query: string, page = 1) =>
    apiClient.get(`/tmdb/search/tv?query=${encodeURIComponent(query)}&page=${page}`),
  
  getMovieDetails: (movieId: number) =>
    apiClient.get(`/tmdb/movie/${movieId}`),
  
  getTVDetails: (tvId: number) =>
    apiClient.get(`/tmdb/tv/${tvId}`),
  
  getTrending: (mediaType: 'movie' | 'tv' | 'all', timeWindow: 'day' | 'week', page = 1) =>
    apiClient.get(`/tmdb/trending/${mediaType}/${timeWindow}?page=${page}`)
};

// User API functions
export const userApi = {
  getCurrentUser: () => apiClient.get('/users/me'),
  createUser: (userData: any) => apiClient.post('/users/', userData),
  getUserById: (userId: number) => apiClient.get(`/users/${userId}`)
};

// Media API functions
export const mediaApi = {
  getMediaList: (skip = 0, limit = 100) => 
    apiClient.get(`/media/?skip=${skip}&limit=${limit}`),
  createMedia: (mediaData: any) => 
    apiClient.post('/media/', mediaData)
};

// Ratings API functions
export const ratingsApi = {
  createRating: (ratingData: any) => 
    apiClient.post('/ratings/', ratingData),
  getUserRatings: (userId: number) => 
    apiClient.get(`/ratings/user/${userId}`)
};

// Annotations API functions
export const annotationsApi = {
  createAnnotation: (annotationData: any) => 
    apiClient.post('/annotations/', annotationData),
  getMediaAnnotations: (mediaId: number, publicOnly = false) => 
    apiClient.get(`/annotations/media/${mediaId}?public_only=${publicOnly}`)
};

// Watchlist API functions
export const watchlistApi = {
  addToWatchlist: (watchlistData: any) => 
    apiClient.post('/watchlist/', watchlistData),
  getUserWatchlist: (userId: number, status?: string) => 
    apiClient.get(`/watchlist/user/${userId}${status ? `?status=${status}` : ''}`)
};

export default apiClient;