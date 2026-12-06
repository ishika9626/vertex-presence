# Attendance System - Quick Start Guide

## Running the Application

### Option 1: Quick Start (Recommended)
Simply double-click `run-dev.bat` to start the development server.

### Option 2: Manual Start
1. Open Command Prompt in this directory
2. Run: `pnpm dev` or `npm run dev`

### Option 3: Full System (Frontend + Python Server)
Double-click `start.bat` to start both the Next.js frontend and Python headcount server.

## First Time Setup

1. **Install Dependencies** (if not already installed):
   ```
   npm install
   ```
   or
   ```
   pnpm install
   ```

2. **Initialize the Database**:
   - Start the server using any of the methods above
   - Visit: http://localhost:3000/db-init
   - Click "Initialize Database"
   - This creates sample data including:
     - Teacher account: username `teacher1`, password `password123`
     - Student account: username `student1`, password `password123`
     - Sample subjects (DBMS, JAVA, OS, etc.)

3. **Access the Application**:
   - Visit: http://localhost:3000
   - Login with the sample credentials above
   - Or create a new account via the signup page

## Troubleshooting

### Database Errors
If you see database-related errors:
1. Visit http://localhost:3000/db-init
2. Click "Initialize Database"

### Port Already in Use
If port 3000 is already in use:
1. Stop any other applications using port 3000
2. Or modify `package.json` to use a different port

### Dependencies Not Found
Run: `npm install` or `pnpm install`

## Project Structure

- `/app` - Next.js application pages and API routes
- `/components` - React components
- `/lib` - Database utilities and helpers
- `/public` - Static assets
- `attendance.db` - SQLite database (created after initialization)

## Default Credentials

After database initialization:
- **Teacher**: username: `teacher1`, password: `password123`
- **Student**: username: `student1`, password: `password123`

## Features

- Student and Teacher login
- Attendance tracking via RFID simulation
- Camera-based headcount integration
- Subject management
- Class scheduling
- Attendance reports and analytics
