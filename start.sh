#!/bin/bash
echo "Starting Attendance System..."
echo ""
echo "Starting Next.js frontend server..."
pnpm dev &
sleep 3
echo ""
echo "Starting Python headcount server..."
python scripts/headcount_server.py &
echo ""
echo "Both servers are starting..."
echo "Frontend: http://localhost:3000"
echo "Python API: http://localhost:8080"
echo ""
echo "Press Ctrl+C to stop all servers"
wait

