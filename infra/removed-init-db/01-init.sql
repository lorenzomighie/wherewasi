-- Database initialization script for My Media Portal
-- Creates the main database and sets up initial configuration

-- Create the main database (this is usually done by the container)
-- CREATE DATABASE mediadb;

-- Create user if it doesn't exist
-- This is typically handled by environment variables in the container

-- Set timezone
SET timezone = 'UTC';

-- Create extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";